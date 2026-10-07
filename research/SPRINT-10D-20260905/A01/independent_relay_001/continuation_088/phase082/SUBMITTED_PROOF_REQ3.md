# Exact nonzero and eventual sequence scope for this repaired request

This complete standalone submission replaces the literal zero-permitting sequence wording of earlier REQ2 I. That old statement and actual correct0/0 service report are preserved as historical evidence, but epsilon_n=0,N_n=6 is a counterexample to its literal I. No prior verdict is a premise here.

In clause I assume epsilon_n is real and nonzero at every index, epsilon_n tends to0, and N_n is an integer at least6. Put eta_n=abs(epsilon_n)>0. The full spectral estimate reproduced below is L_n=k²Id+epsilon_n H_*+R_n, with norm R_n≤C eta_n² K2^(2N_n)D_(N_n)². Thus norm R_n/eta_n→0 under the stated hypothesis. The seven nonzero eigenvalues of H_* stay separated by at least eta_n mu_*/2 eventually, while the actual nodal field pins exactly one at k² and the complete Riesz projection excludes modes outside the cluster. The nonzero plane coefficient then supplies the physical phase contradiction. At zero, division by eta is unavailable and E8 remains, so zero is deliberately excluded. This is precisely the nonzero premise already present in the full R4 carrying theorem below.

In J all conclusions from the sequence premise are eventual. Positive epsilon and N→infinity with epsilon D_NK_*^N→0 imply epsilon→0. The complete negative linear/quadratic splitting and uniform remainder proved below apply for sufficiently large indices, not arbitrary initial terms of the sequence. H retains its valid epsilon=0 nodal construction; F and G already impose a punctured parameter neighborhood. No other analytic or physical claim is enlarged.

# Complete proof of scoped C088 F–J

This proof reproduces the complete carrying arguments and exact computation source/output. Module headers retaining AUTHOR_RESEARCH or historical review status describe their preparation history; no prior verdict is used as a premise. The selected claims concern the explicitly auxiliary I_epsilon family, never the original pure-plane endpoint epsilon=1.

## Proof map and normalization
F is proved completely by the actual error-cost module; the E-correction rate comparison carries the complete earlier E proof below. G uses the complete physical fixed-chart proof, exact rank7/full-E computation, uniform resonant residual and actual finite7 contraction modules. H is the full nodal/tail-return module, with its final positive-activation scope. I is the complete full-Riesz8 moving-cutoff module. J is the complete critical axisymmetric module with exact rational angular source and output; it uses full rank2 restriction, not a truncated moving spectrum. All named sources, hypotheses, physical response domains and limitations are given in the modules.

Some modules normalize the far field by s=e^{ikr}F/r and others by s=e^{ikr}F/(4pi r); conversion is the fixed factor4pi. Their complete equality statements, positive bounds, real modal equations in outgoing Hankel coefficients, and logarithmic exponents are invariant under that conversion. Each module derives coefficients in its declared convention. Delta may also be reversed between a-b and b-a; norms/equality are unchanged, and the seven-coordinate equation explicitly uses b-a. Seed symbols differ: x=ka,y=kb, amplitude M=sqrt(4pi); in certain modules the letter A denotes that amplitude, while elsewhere A denotes x. These are literal notational aliases of the same explicitly displayed seed.

The exact source/output certificates are reproduced after the analytic modules. Floating displays in interval JSON are not premises; every sign decision uses exact rational endpoints and the full analytic spectral exhaustion. All critical angular coefficients come from rational series with analytic denominators near1/N=0, with the remainder proof supplied in J. No numerical scattering residual is used.


---
# Complete carrying module: tasks/R1/ACTUAL_ERROR_COST_PROOF.md

# Exact logarithmic error-versus-real-wall-cost law near the actual radial seed

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. This new proof is separate from the frozen earlier modules. It concerns the complete actual complex far field under the actual radial-plus-plane incidence, in a fixed real smooth graph neighborhood. It does not solve the original pure-plane problem.

## 1. Exact definitions and hypotheses

Fix k>0, d∈S² and

    L=2π, σ=(−15+sqrt(40L²−375))/4,
    A=(−L+sqrt(L²+4σ))/2, B=A+L,
    a=A/k, b=B/k, M=√(4π).

The elementary inequalities 3<π<22/7 and π²<10 imply 0<σ<5 and 0<A<5/6<1. The exact reference fields are

    I0(x)=M j0(k|x|),
    U0(r)=M exp(−iA)sin(kr−A)/(kr),
    U0−I0=−M exp(−iA)sin A·exp(ikr)/(kr).

They show that the complete balls B_a,B_b have the same actual scattered field under I0. Their outward material-normal derivatives are q_a=M exp(−iA)/a and q_b=M exp(−iA)/b. The incident family is ALWAYS

    Iε=(1−ε)I0+εp_d, p_d(x)=exp(ikx·d), ε real,
    η=|ε|.

Fix m≥5, 0<α<1, and X=C^(m,α)(S²;R). For real C-infinity functions f_a,f_b define the graph obstacles

    D_j(f_j)={rθ:0≤r<r_j+f_j(θ)}, r_a=a,r_b=b,
    δ(f)=||f_a||_X+||f_b||_X.

Choose a fixed sufficiently small δ0>0 so every δ(f)<δ0 gives positive, strictly nested, complete smooth radial graphs with connected exteriors. Let F_j(f_j,ε) be the COMPLETE ACTUAL scattered far field under Iε, normalized by

    s_j(rθ)=exp(ikr)F_j(θ)/(4πr)+O(r^-2).

Put Δ(f,ε)=F_a(f_a,ε)−F_b(f_b,ε) and R(f,ε)=||Δ(f,ε)||_(L²(S²)). All graph norms are pullbacks to the unit sphere in physical displacement units. All far-field norms are complex L² norms on the entire sphere.

For 2/3<γ<1 and C0>0 define the actual admissible class and its error infimum by

    A_(γ,C0)(ε)={real C-infinity graph pairs above:
                   δ(f)<δ0 and δ(f)≤C0η^γ},
    E_(γ,C0)(ε)=inf_(f∈A_(γ,C0)(ε)) R(f,ε).           (1.1)

This class is nonempty because it contains the two reference balls. No existence of a minimizing pair is assumed. The incidence is the same Iε for every member of the class. The entire shell eigenspace is allowed: no resonant control, angular degree, or actual response component is removed from the class.

The main theorem, stated at the end, is the universal lower bound and matching logarithmic infimum law

    R(f,ε)≥cτ η^(3−2γ+τ),
    lim_(|ε|→0) log E_(γ,C0)(ε)/log|ε|=3−2γ.          (1.2)

It is valid for either sign of ε, with uniform constants after decreasing the fixed neighborhood. Section7 also identifies the exact logarithmic full-error rate of the earlier E correction and of the general-cutoff actual nodal families.

## 2. Physical fixed-chart solution map and its actual remainder

Fix a sphere r=R>b enclosing all graphs. Extend f_j bounded-linearly to a collar vector field V_j=E_jf_j, with V_j(r_jθ)=f_j(θ)θ and V_j=0 near r=R. The map Φ_f=Id+V_j is a real diffeomorphism for small ||f_j||_X. On Ω_j=B_R\closure(B_(rj)) let Vspace_j={u∈H¹(Ω_j):γ_(rj)u=0}. The ACTUAL total field pulled back by Φ_f solves

    a_f(u,v)=<g_ε,γ_Rv>,
    a_f(u,v)=∫_(Ωj)[C_f∇u·∇conjugate(v)−k²J_fu conjugate(v)]
                    −<Λ_kγ_Ru,γ_Rv>,
    J_f=det DΦ_f, C_f=J_f(DΦ_f)^−1(DΦ_f)^−T,
    g_ε=(∂r−Λ_k)Iε|_(r=R).                           (2.1)

Here Λ_k is the exact outgoing DtN map on the fixed enclosing sphere. Its degree-l eigenvalue is kH_l'(kR)/H_l(kR), H_l=j_l+iy_l. The prime in this expression denotes differentiation of the argument.

For completeness the reference operator a_0 is an isomorphism Vspace_j→Vspace_j*. The finite positive identity proved in section3 implies Re(H_l'/H_l)<0; the recurrence gives |H_l'/H_l|=O(l+1), so Λ_k is bounded H^(1/2)→H^(−1/2). Adding (k²+1) times the L² pairing makes the real part of the form coercive. The compact embedding H¹→L² makes a_0 Fredholm of index zero. In its kernel, the imaginary identity and the Wronskian give

    Im[kH_l'(kR)/H_l(kR)]
                     =1/[kR²|H_l(kR)|²]>0.

Thus every outer trace coefficient is zero. The exact weak boundary condition gives zero outer normal trace too. Extension by zero across the outer sphere and constant-coefficient unique continuation give u=0. Index zero proves invertibility. No bounded-shell nonresonance enters this argument.

The matrices in(2.1) are analytic in f as L-infinity multipliers: DΦ depends linearly on f, its determinant is polynomial and its inverse has a norm-convergent matrix series. Hence a_f^−1 is analytic in bounded operator norm on a fixed small X ball. The right side is affine in ε. The pulled-back solution and its fixed outer trace are therefore analytic in f and affine in ε, with uniform derivatives on a smaller fixed ball.

The actual first physical shape derivative must be distinguished from the material pullback derivative. Along Φ_t=Id+tE_jh, let u_t=U_t∘Φ_t. The material derivative dot u has zero inner trace. The physical Eulerian derivative is

    w=dot u−(E_jh)·∇U0.                              (2.2)

This follows by differentiating U_t=u_t∘Φ_t^−1 on compact exterior subsets; composition tends strongly to the identity in H¹, and U0 is smooth. Differentiating the physical Helmholtz equation there proves that w solves it. On the reference wall the tangential gradient of the zero trace is zero, so γw=−h q_j. Near r=R the extension vanishes, hence w=dot u and its transparent condition is outgoing. Outgoing exterior uniqueness identifies it with the physical solution with that boundary value. The incident derivative is separately linear, at the undeformed geometry.

Taylor's formula in(2.1), followed by this fixed-outer identification, therefore produces an ACTUAL outgoing remainder field E outside r=R such that

    ||E(R·)||_(H^(1/2)(S²))≤C(δ²+ηδ).                (2.3)

The field E is obtained by subtracting the reference scattered fields and the actual first shape and incident variations from the actual scattered-field difference. Its incident part is zero because incidence is exactly affine in ε. Constants in(2.3) are uniform over the whole fixed graph chart before any degree is selected. Its full far-field norm obeys the same upper bound, but the stronger physical trace bound is used below.

The outgoing trace-to-far-field map on r=R is bounded H^(1/2)→L²: divide each trace coefficient by H_l(kR) and multiply by (4π/k)(−i)^(l+1); section3's lower Hankel bound makes these multipliers bounded. This construction establishes existence, physical identification and analytic continuity of the complete actual fields used throughout the proof.

## 3. Exact fixed-radius spherical estimates

Set D_l=(2l−1)!!, D_0=1. The spherical recurrence F_(l+1)=(2l+1)F_l/z−F_(l−1), with H_0=−i exp(iz)/z, gives for fixed z>0

    |H_l(z)|≤K_zD_l/z^(l+1),
    K_z=sqrt(1+z²)exp(z²/2).                           (3.1)

Indeed for T_l=z^(l+1)|H_l(z)|/D_l the recurrence gives T_(l+1)≤T_l+z²T_(l−1)/[(2l−1)(2l+1)], with T_0=1,T_1=sqrt(1+z²). Successive maxima and Σ_(l≥1)1/[(2l−1)(2l+1)]=1/2 prove(3.1).

There is also the exact positive identity

    z²|H_l(z)|²=Σ_(j=0)^l c_(l,j)z^(−2j),
    c_(l,j)=(l+j)!(2j)!/[(l−j)!(j!)²2^(2j)].          (3.2)

To verify it, the recurrence gives H_l as exp(iz)/z times a finite polynomial in z^−1 whose alternating real/imaginary powers make its squared modulus even. Put v=zH_l and w=|v|². The radial equation implies

    w'''+4[1−l(l+1)/z²]w'+4l(l+1)w/z³=0.

The constant coefficient is1, and substitution of the finite even polynomial gives

    c_(l,j+1)=(2j+1)(l−j)(l+j+1)c_(l,j)/[2(j+1)],

which yields(3.2). In particular c_(l,l)=D_l², so

    |H_l(z)|≥D_l/z^(l+1).                             (3.3)

The identity also gives the negative logarithmic derivative used in section2 because |H_l(z)|² is a positive sum of strictly decreasing powers z^(−2j−2).

Rodrigues integration gives

    j_l(z)=z^l/[2^(l+1)l!]∫_(-1)^1 exp(izt)(1−t²)^l dt.

Taking absolute values, and using cos(zt)≥1−z²t²/2 with weighted second moment1/(2l+3), yields

    |j_l(z)|≤z^l/[(2l+1)D_l],
    j_l(z)≥z^l/[(2l+1)D_l]·[1−z²/(2(2l+3))].       (3.4)

For 0<A<1 let S_l=A^(l+1)(−y_l(A))/D_l. The signed recurrence gives S_(l+1)=S_l−A²S_(l−1)/[(2l−1)(2l+1)], with S_0=cos A, S_1=cos A+A sin A. Strong induction proves 0<S_l≤S_1 and S_l≥S_1/2 for l≥1: telescope from S_1, bound every preceding S_j by S_1, and use the sum less than1/2. Since cos A>1/2,

    −y_l(A)≥D_l/(4A^(l+1)).                           (3.5)

For the determinant Δ_l^rad=j_l(A)y_l(B)−j_l(B)y_l(A), equations(3.1),(3.4),(3.5) imply, for all sufficiently large l,

    −j_l(B)y_l(A)≥B^l/[8(2l+1)A^(l+1)],
    |j_l(A)y_l(B)|≤K_BA^l/[(2l+1)B^(l+1)].

The ratio of the second bound to the first is at most8K_B(A/B)^(2l+1), which tends to zero. Thus

    Δ_l^rad≥B^l/[16(2l+1)A^(l+1)]>0.                 (3.6)

No inverse will be taken in a low resonant degree.

## 4. Unequal actual outgoing coefficients and the error-cost inequality

Let Z_l=sqrt((2l+1)/(4π))P_l(θ·d), a normalized REAL zonal harmonic. The actual plane coefficient against j_l(kr)Z_l is c_l=sqrt(4π(2l+1))i^l. In degrees l≥1 the subtraction of I0 changes nothing.

Write f_(j,l) for the real graph coefficient against Z_l. After multiplication by exp(iA), the real shape-derivative columns of the difference a minus b are

    u_l=−Q_a/H_l(A), v_l=Q_b/H_l(B),
    Q_a=M/a,Q_b=M/b.

The actual incident-derivative outgoing difference is −exp(−iA)z_l, where

    z_l=exp(iA)c_l[j_l(A)/H_l(A)−j_l(B)/H_l(B)].       (4.1)

Let t_(Δ,l) be the outgoing Hankel coefficient of the COMPLETE ACTUAL difference Δ in this mode, and let t_(E,l) be the corresponding coefficient of the actual remainder(2.3). The exact first Taylor decomposition, WITHOUT an equality-of-data assumption, is

    u_l f_(a,l)+v_l f_(b,l)
      =εz_l+exp(iA)[t_(Δ,l)−t_(E,l)].                 (4.2)

This is the relevant unequal-coefficient equation. Setting t_(Δ,l)=0 would require exact data equality and is not done here.

The two columns form a two-by-two REAL matrix. Its determinant is

    Im(conjugate(u_l)v_l)
       =Q_aQ_b Δ_l^rad/[|H_l(A)|²|H_l(B)|²].

The norm of the first row of its inverse is exactly

    d_l=|H_l(A)|²|H_l(B)|/[Q_a|Δ_l^rad|]
       ≤C C1^l(1+l)^p D_l³,                          (4.3)

where the inequality follows by direct substitution of(3.1),(3.6), with p=1 sufficient. All constants are fixed physical constants.

For target z_l and no discrepancy, the first real coordinate of the inverse is

    f_l* =−a sqrt(4π(2l+1))/M
       ·[cos(A+lπ/2)j_l(A)+sin(A+lπ/2)y_l(A)].       (4.4)

One may verify(4.4) without setting any actual data equal: putting C=exp(iA)c_l, the two proposed coordinates are −Re(C conjugate(H_l(A)))/Q_a and −Re(C conjugate(H_l(B)))/Q_b. Substitution in the columns gives exactly C[j_l(A)/H_l(A)−j_l(B)/H_l(B)], since the difference of y/H ratios is i times the difference of j/H ratios. Invertibility from(3.6) proves the claim.

Choose the fixed parity on which |sin(A+lπ/2)|≥1/√2. Equations(3.4),(3.5) control actual cancellation:

    |cosφ j_l(A)+sinφ y_l(A)|
      ≥[1/(4√2)−1/45]D_l/A^(l+1)
      ≥D_l/[8A^(l+1)], l≥2.

Hence on that parity, for all sufficiently large l,

    |f_l*|≥sqrt(2l+1)D_l/(8kA^l)≥cD_l.              (4.5)

Applying the first inverse row to(4.2) and using real control gives the exact inequality

    η|f_l*|≤|f_(a,l)|+d_l|t_(E,l)|+d_l|t_(Δ,l)|.    (4.6)

The first term is at most Cδ. By(2.3),(3.3), the ACTUAL physical remainder coefficient satisfies

    |t_(E,l)|≤C(δ²+ηδ)(kR)^(l+1)/D_l.               (4.7)

For the ACTUAL nonzero far-field discrepancy the normalized far multiplier gives directly

    |t_(Δ,l)|=(k/(4π))|<Δ,Z_l>|
                           ≤(k/(4π))||Δ||_2.       (4.8)

This is a single normalized spherical coefficient of the full L² far field; it is not a norm of the plane's Dirac angular measure. Combining(4.3),(4.5)–(4.8), with fixed enlarged constants,

    cηD_l≤Cδ
       +C C2^l(1+l)^p D_l²(δ²+ηδ)
       +C C3^l(1+l)^q D_l³ R(f,ε).                  (4.9)

Every actual angular mode remains in the physical remainder and in R. Only a necessary scalar projection of the complete equation has been tested. Arbitrary nonaxisymmetric graph components and all shell-resonant controls are allowed.

## 5. Universal lower bound under the literal budget

Fix 2/3<γ<1, C0>0, τ>0, and suppose δ≤C0η^γ. Choose

    0<s<min((3γ−2)/2,τ/4), a_*=1−γ+s>0.

On the surviving parity select the largest l with D_l≤η^(−a_*). Then, for small η, it exceeds all previous thresholds and

    η^(−a_*)/[(2l+1)(2l+3)]<D_l≤η^(−a_*).           (5.1)

Because D_l≥l!≥(l/e)^l, one has l=o(log(1/η)). Every fixed exponential times polynomial in l is therefore η^(−o(1)). Divide(4.9) by ηD_l. The normalized control, quadratic-remainder, and mixed-remainder terms are bounded respectively by constants times

    η^(s−o(1)),
    η^(3γ−2−s−o(1)),
    η^(2γ−1−s−o(1)).                                (5.2)

All tend to zero. The last exponent is positive because s<(3γ−2)/2<2γ−1. Their constants depend only on the fixed budget and chart, not on the chosen graph pair. Absorbing these three terms uniformly leaves

    R(f,ε)≥c η/[C3^l(1+l)^q D_l²].                  (5.3)

Since τ−2s>0, for all sufficiently small η one has C3^l(1+l)^q≤η^(−(τ−2s)), after absorbing fixed constants. The upper bound on D_l in(5.1) yields

    R(f,ε)≥cτ η^[1+2(1−γ+s)+(τ−2s)]
             =cτ η^(3−2γ+τ).                        (5.4)

This proves the proposed actual-data lower bound, uniformly over the complete admissible budget class. No regularity of the graph as a function of ε was assumed.

## 6. Actual nodal upper construction with a literal budget

This section reconstructs and specializes R6's `NODAL_FULL_TAIL_RETURN_PROOF.md`, read in full. Its underlying finite real-phase field is older local author material; no global novelty claim is made. The contribution here is its precise combination with the universal actual-data lower bound and a cutoff enforcing the literal budget.

For finite N define

    p_N=Σ_(l=0)^N(2l+1)i^l j_l(kr)P_l(θ·d),
    C_l=exp(iA)[(2l+1)i^l−M·1_(l=0)],
    V_N=exp(−iA)Σ_(l=0)^N
             [Re C_l j_l(kr)+Im C_l y_l(kr)]P_l,
    U_(ε,N)=U0+εV_N,
    I_(ε,N)=I0+ε(p_N−I0).                            (6.1)

Here exp(iA)U_(ε,N) is real for every real ε. Direct subtraction gives

    V_N−(p_N−I0)=−i exp(−iA)Σ_(l=0)^N Im C_l H_l P_l.

Thus U_(ε,N) is the entire incidence I_(ε,N) plus a finite outgoing sum, whose only possible singularity is at the origin. The unperturbed real radial derivatives at both walls are M/a and M/b, nonzero.

On fixed disjoint collars of a and b, recurrence differentiation and(3.1),(3.4) give

    ||V_N||_(C^(m+1,α))≤C K^N D_N.                   (6.2)

Here is a sufficient direct justification of uniformity. The z interval is bounded away from zero; each fixed radial derivative is a finite combination of neighboring spherical orders with polynomial-in-l coefficients, by H_l'=H_(l−1)−(l+1)H_l/z and its j version. Angular Legendre coefficient sums obey S_(l+1)≤2S_l+S_(l−1), hence S_l≤3^l; differentiating its polynomial finitely many times adds only fixed powers of l. One extra derivative controls the Hölder norm. All these factors can be absorbed in a fixed K^N, and D_l≤D_N for l≤N. This proves(6.2).

Solve the REAL equations U_(ε,N)(r_j+g_j(θ),θ)=0. At zero their graph derivatives are the nonzero constants above. On a fixed small X ball the derivative differs from that constant multiplication by at most C(||g_j||_X+η||V_N||_(C^(m+1,α))). A contraction after division by the constant gives, whenever ηK^ND_N is small, real graphs g_j with

    δ_N:=||g_a||_X+||g_b||_X≤C_G ηK^ND_N.            (6.3)

The constants are independent of N. These graphs are C-infinity: the defining function is a finite smooth analytic spherical sum and its radial derivative stays nonzero, so the ordinary local implicit theorem gives smoothness in each angular chart. Their small C¹ norms give positive strictly nested embedded walls, each containing the origin with connected exterior. The finite outgoing singularities are therefore strictly inside both solids. By exterior uniqueness U_(ε,N) is the actual total field for I_(ε,N) on each complete obstacle. Consequently their COMPLETE scattered far fields agree for that auxiliary truncated incidence.

Now restore the ENTIRE actual incidence Iε on these SAME graphs. Put t_N=p_d−p_N. Linearity gives the exact physical difference

    Δ_N(ε)=ε(F_(D_a(g_a))[t_N]−F_(D_b(g_b))[t_N]).    (6.4)

No equality is asserted here under the restored full incidence. Its complete tail is retained in both actual exterior responses.

The legitimate outer forcing of t_N is g_N=(∂r−Λ_k)t_N on r=R. The Wronskian gives for each regular mode

    (∂r−Λ_k)[j_l(kr)P_l]|R
                     =−i/[kR²H_l(kR)]P_l.            (6.5)

Using(3.3), the exact Legendre norm4π/(2l+1), and the Sobolev weights, the full infinite sum yields

    ||g_N||_(H^(−1/2)(S_R))≤C K^N/D_N.              (6.6)

One can bound the series directly: its fixed polynomial factors times K^l/D_l have successive ratios tending to zero. After a fixed threshold their positive squared majorant ratios are below1/2, and the finitely many earlier terms are absorbed in C,K. No incoming-density norm is used.

For any entire incidence t with forcing g=(∂r−Λ_k)t, the same fixed-domain operator(2.1) gives uniformly

    ||F_(D_j(g_j))[t]−F_(B_rj)[t]||_2
                ≤C||g_j||_(C¹)||g||_(H^(−1/2)(S_R)). (6.7)

Indeed the two pulled-back solutions have the SAME outer forcing; the inverse identity a_f^−1−a_0^−1=a_f^−1(a_0−a_f)a_0^−1 is bounded by C||f||_(C¹). Their total traces differ by an outgoing trace, because their common incidence cancels. The fixed outer trace-to-far-field map is bounded, proving(6.7).

On a reference ball, the actual tail outgoing coefficients are −(2l+1)i^l j_l(kr_j)/H_l(kr_j), l>N. Equations(3.3),(3.4) and the full Parseval sum give

    ||F_(B_a)[t_N]−F_(B_b)[t_N]||_2≤C K^N/D_N².     (6.8)

Adding and subtracting both reference-ball responses in(6.4), and using(6.3),(6.6)–(6.8), proves

    R_N(ε)≤C_R[ηK^N/D_N²+η²K^N],
    δ_N≤C_GηK^ND_N,                                 (6.9)

after enlarging ONE fixed K>1 to absorb products and polynomial factors. The second term is the actual physical feedback of the restored infinite tail on the two deformed obstacles. It has not been erased by the auxiliary exact equality.

To enforce the literal budget, choose N as the largest nonnegative integer satisfying

    K^ND_N≤T(η), T(η)=(C0/C_G)η^(γ−1).              (6.10)

For small η, T→∞, N→∞, ηK^ND_N→0 and δ_N≤C0η^γ. Thus these actual smooth graph pairs belong to the exact class(1.1). Maximality and D_(N+1)=(2N+1)D_N give

    T/[K^(N+1)(2N+1)]<D_N≤T/K^N.                   (6.11)

Also N=o(log(1/η)), by D_N≥N! and D_N≤T. Substitution in(6.9) yields

    R_N(ε)≤C η^(3−2γ)K^(3N+2)(2N+1)²
                                  +Cη²K^N
            ≤Cρ η^(3−2γ−ρ)                         (6.12)

for every ρ>0 and sufficiently small η. The last step uses 3−2γ<2 and K^N(1+N)^q=η^(−o(1)). The graph and response constructions are valid uniformly for either sign of ε.

## 7. Exact logarithmic consequences and comparison with earlier constructions

The lower bound(5.4) holds for every element of the class. Taking its infimum and inserting the literal-budget witness(6.12) gives, for every τ,ρ>0,

    0<cτ η^(3−2γ+τ)≤E_(γ,C0)(ε)
                         ≤Cρ η^(3−2γ−ρ).            (7.1)

The infimum is therefore strictly positive for all sufficiently small nonzero ε, without invoking compactness or a minimizer. Dividing logarithms by the negative number log η gives limsup≤3−2γ+τ and liminf≥3−2γ−ρ. Letting τ,ρ decrease to zero proves the exact exponent in(1.2).

For comparison, use the same actual nodal construction with the simpler cutoff N largest with D_N≤η^(−(1−γ)), without the K budget factor. Equations(6.9), the next-factorial gap, and N=o(log(1/η)) give

    δ_N≤η^(γ−o(1)), R_N≤η^(3−2γ−o(1)).              (7.2)

For any fixed γ'<γ with 2/3<γ', the cost bound eventually gives δ_N≤Cη^γ'. Applying(5.4) with γ' and then letting γ' increase to γ and τ decrease to zero proves

    lim_(|ε|→0) log R_N(ε)/log|ε|=3−2γ.              (7.3)

In particular this restored FULL residual is nonzero at all sufficiently small activations. This conclusion could not be drawn from the nodal construction's upper bound alone.

The earlier E graphs f=εh^N with D_N≈η^(−1/4) are different graphs from the exact auxiliary nodal graphs. Their already proved actual estimates are δ_E≤Cρ η^(3/4−ρ) and R_E≤Cρ η^(3/2−ρ). For each 2/3<γ'<3/4 the first makes(5.4) applicable. Letting γ' increase to3/4 and τ decrease to zero, and combining with that full upper bound, gives

    lim_(|ε|→0) log R_E(ε)/log|ε|=3/2.                (7.4)

No continuity in ε is assumed: the moving cutoff can jump.

The cost exponent for the witnesses is also sharp in the logarithmic sense, although no displacement lower bound was used to construct them. For either the general family(7.2) or the literal-budget family, if δ≤η^(γ+t) along any sequence for a fixed 0<t<1−γ, then applying(5.4) with γ+t and τ=t/2 gives R≥cη^(3−2γ−3t/2), whereas its known upper bound with ρ=t/2 gives R≤Cη^(3−2γ−t/2), a contradiction for small η. Thus δ>η^(γ+t) eventually. Together with δ≤η^(γ−o(1)) this proves log δ/log η→γ. The same argument gives cost exponent3/4 for the E graphs. This inference concerns the explicit witnesses; it asserts neither a minimizer nor a uniform lower cost bound for every graph pair.

## 8. Hostile checks, exact scope, and dependencies

The universal lower bound includes arbitrary nonaxisymmetric real smooth graph pairs in the fixed neighborhood, all resonant motions and all complete response modes. Its single tested high degree is selected after the uniform actual physical estimate. The low resonances are never inverted or discarded. The degree-zero incident subtraction is included in every actual upper construction; it has no role in the high-mode lower projection.

An arbitrary complex two-wall loading would invalidate the real inverse argument. Likewise replacing t_(Δ,l) by zero before(4.2) would prove only an equality obstruction and would not establish this error law. The exact-check script includes a nonzero-discrepancy instance of(4.2) with both real controls, verifying the signs and factors rather than testing only the exact-target case.

The critical γ=2/3 endpoint is excluded: the positive margin3γ−2 used to choose s disappears there. The endpoint γ=1 and budgets C0=0 are also outside the infimum theorem. In particular with zero budget only the reference balls are available and their residual is of order η; one must not apply the positive-budget optimal exponent statement silently to that case. No finite-regularity relaxation of the stated C-infinity class is used to obtain a minimizer.

The full physical construction remains near this auxiliary radial seed for |ε| small. The estimates give no result at ε=1, do not connect arbitrary original pairs to the seed, and do not prove original-class uniqueness or an original coefficient-one-plane counterpair. The first open original arrow is admissible actual full-response continuation to the original pure-plane endpoint, or a static obstruction there.

The proposed lower inequality and cutoff exponent were supplied in the root author note `phase_082/ROOT_ACTUAL_RESIDUAL_COST_LOWER_BOUND.md`, read in full. R1 independently reconstructed(4.2)–(5.4) and supplied the literal-budget nodal upper construction and exact infimum theorem. R6's `NODAL_FULL_TAIL_RETURN_PROOF.md` was read in full; its actual nodal/full-tail argument is reconstructed in section6 with this proof's4π normalization. No root or author verdict is used as a mathematical premise. The prior complete D_V2 and E_V3 proofs supply consistent context, but all carrying estimates needed for the infimum theorem are proved above.

The first-derivative source previously read in full is Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems9 (1993),81–96, DOI10.1088/0266-5611/9/1/005; paper_id `Kirsch1993DomainDerivative`, theorem_id `Theorem2.1` and following Remarks(a),(b), no arXiv id. Its precise relevant statement is that for a bounded connected C² sound-soft obstacle in R² or R³, at fixed positive k and plane incidence, every real C² boundary deformation has far-field derivative given by the outgoing Helmholtz solution with boundary value minus normal displacement times the actual total normal derivative, with compact-exterior field convergence. Its assumptions hold for the reference balls; smooth linear superposition covers I0. The stronger fixed-chart analyticity and actual Taylor estimate used here are derived in section2, rather than attributed to that first-derivative theorem. The fresh native theorem-search returns are preserved and unrelated; none is imported.

Reproducibility: the proof uses exact finite spherical identities, the physical variational problem, the actual nodal equation and explicit factorial thresholds. `ACTUAL_ERROR_COST_EXACT_CHECKS.py` and its raw log check real unequal-modal algebra, exponent arithmetic and literal-budget cutoff inequalities using exact integers/rationals. These checks are algebra support, not a numerical PDE certificate. No solver, installation, descendant, verifier, service, Git or Goal call was used. Earlier frozen proof bytes are unchanged.

# theorem: uniform actual error-cost bound and exact logarithmic infimum law

## statement

For the fixed k,d, explicit radial seed, actual incidence Iε, normalization, fixed real X=C^(m,α) graph chart and admissible C-infinity class defined in section1, fix any γ∈(2/3,1) and C0>0. For every τ>0 there are constants cτ>0 and ητ>0 such that every 0<|ε|<ητ and every f∈A_(γ,C0)(ε) satisfy

    ||F_a(f_a,ε)−F_b(f_b,ε)||_(L²(S²))
                               ≥cτ |ε|^(3−2γ+τ).

For every ρ>0 there are actual pairs in that same literal budget class, for all sufficiently small nonzero ε, with full residual at most Cρ|ε|^(3−2γ−ρ). Consequently E_(γ,C0)(ε)>0 for all sufficiently small nonzero ε and

    lim_(|ε|→0) log E_(γ,C0)(ε)/log|ε|=3−2γ.

The infimum need not be attained; no compactness or minimizing-pair assertion is made. The earlier E correction has actual full-error logarithmic exponent3/2. The general actual nodal families with D_N≈|ε|^(−(1−γ)) have full-error logarithmic exponent3−2γ and cost logarithmic exponentγ. All statements are local to small activation of the auxiliary radial-plus-plane incidence and imply no original-plane endpoint result.

## proof

Sections2–4 prove the actual unequal-data inequality(4.9), including the material/Eulerian identification and the physical outgoing remainder gain. The surviving-parity factorial choice in section5 gives the universal lower bound uniformly over the stated class. Section6 constructs complete admissible smooth nodal obstacles and recomputes BOTH actual responses after restoring the full incidence; its cutoff(6.10) enforces the literal budget and yields(6.12). These two estimates prove the positive-infimum and exact logarithmic law through(7.1). The same lower bound with slightly smaller budget exponents proves the explicit-family logarithmic conclusions in section7. QED.

Terminal verdict for this bounded author packet: CHECKPOINT. Original complete problem: UNRESOLVED.


---
# Complete carrying module: tasks/R1/NONLINEAR_RATE_BARRIER_PROOF_V2.md

# A nonlinear local rate barrier at the actual radial same-data seed

Version2. The frozen version1 is preserved byte-for-byte. This version supplies the explicit material-to-Eulerian bridge requested independently by the PHYSICS and ANALYSIS reviewers; it changes no statement or quantitative exponent.

AUTHOR_RESEARCH; no independent verification claimed. RH_MODE=RETHLAS_ONLY. This statement concerns an actual auxiliary radial seed and its actual plane perturbation. It does not replace or settle the original arbitrary-obstacle, coefficient-one-plane problem.

## 1. Exact selected statement

Fix the original k>0 and d∈S². Put

    L=2π, σ=(−15+sqrt(40L²−375))/4,
    A=(−L+sqrt(L²+4σ))/2, B=A+L,
    a=A/k, b=B/k, M=√(4π).

For real smooth f_a,f_b on S² define the radial-graph obstacles

    D_j(f_j)={rθ:0≤r<r_j+f_j(θ)},    r_a=a, r_b=b.

Choose a fixed Banach norm X=C^(m,α)(S²;R), m≥5 and 0<α<1, and set δ=||f_a||_X+||f_b||_X. Restrict to a sufficiently small fixed ball δ<δ0 so these are positive, nested, smooth radial graphs with connected exteriors. Use the same physical incidence on both:

    I_ε=(1−ε)I0+εp_d,
    I0(X)=M j0(k|X|),  p_d(X)=exp(ik X·d),    ε real.

Let F_j(f_j,ε) be the complete complex far field of the ACTUAL sound-soft response to I_ε, in the normalization s=exp(ikr)F/(4πr)+O(r^-2).

For every γ>2/3 and every C0<∞ there is ε0>0 such that no 0<|ε|<ε0 and no such real smooth graph pair satisfy simultaneously

    F_a(f_a,ε)=F_b(f_b,ε) on all S²,
    δ≤C0 |ε|^γ.                                             (1.1)

Equivalently, exact same-data pairs cannot approach this seed with graph size O(|ε|^γ) for any γ>2/3. This is a static statement about possible sequences; differentiability, analyticity, or even continuity of f as a function of ε is not assumed.

The complete shell eigenspace is retained. This seed has at least eight real eigenfunctions at k², including the radial and all seven degree-three modes. No conclusion at γ=2/3 or below is asserted. No existence of any exact pair with ε≠0 is asserted.

## 2. Actual reference fields and normalization

The exact physical reference total field is

    U0(r)=M exp(−iA)sin(kr−A)/(kr),
    s0(r)=−M exp(−iA)sin A·exp(ikr)/(kr).

It satisfies U0=I0+s0, is zero at a and b, and only s0 is outgoing. Exterior uniqueness identifies the same U0 for both reference balls. The actual outward material-normal derivatives are

    q_a=M exp(−iA)/a,      q_b=M exp(−iA)/b.                  (2.1)

The inequalities 3<π<22/7 and π²<10 give 0<σ<5, 0<A<5/6 and B<299/42, hence B²<56. Every shell-resonant spherical degree satisfies ℓ≤6 by the radial Dirichlet energy identity. All of those degrees remain in the argument; they are never inverted or discarded. Here is the exact high-multiplicity calibration. The recurrence gives H3(z)=exp(iz)P(z)/z⁴, where P(z)=z³+6iz²−15z−15i. Direct expansion gives Im(P(B)conjugate(P(A)))=−(B−A)[6(AB)²+45AB+225−15(B−A)²]=0, since AB=σ and 2σ²+15σ+75−5L²=0. Also exp(i(B−A))=1. Thus j3(kr)y3(A)−y3(kr)j3(A) vanishes at both a and b. It is nonzero by the radial Wronskian j3 y3'−j3' y3=1/z². Multiplication by all seven real degree-three spherical harmonics gives seven independent shell eigenfunctions, in addition to the radial mode. This is not a numerical eigenvalue claim, and no assertion that these modes exhaust E is made.

Use real orthonormal spherical harmonics. The normalized zonal harmonic is Z_ℓ(θ)=sqrt((2ℓ+1)/(4π))P_ℓ(θ·d). The coefficient of the actual plane in this mode is

    c_ℓ=sqrt(4π(2ℓ+1)) i^ℓ.

Only degree zero is affected by subtracting I0. All selected degrees below are large and therefore use this exact coefficient without any incident truncation.

Write H_ℓ=j_ℓ+i y_ℓ for the outgoing spherical Hankel function, and D_ℓ=(2ℓ−1)!!, with D0=1. A term t_ℓ H_ℓ(kr)Z_ℓ has normalized far-field coefficient (4π/k)(−i)^(ℓ+1)t_ℓ. Every conversion between far field and outgoing coefficient below retains this fixed factor.

## 3. A genuine fixed-chart quadratic remainder

We prove the required remainder in the physical field trace, rather than assume a formal Newton expansion.

Fix R>b+1, enlarged if necessary in physical units, and let Ω_j=B_R\closure(B_(r_j)). Let V_j={u∈H¹(Ω_j):γ_(r_j)u=0}. Extend each graph f_j by a bounded linear real extension E_j f_j to a C¹ vector field supported in a collar of its reference inner sphere, zero near ∂B_R, with E_j f_j(r_jθ)=f_j(θ)θ. For δ0 small, Φ_f=Id+E_j f is a C¹ diffeomorphism from Ω_j to the deformed truncated exterior. Positivity of its Jacobian and preservation of the walls follow from ||E_jf||_(C¹) being small. Smooth f gives a smooth diffeomorphism and the original admissible smooth obstacle.

Let Λ_k be the outgoing exterior DtN map on the fixed sphere ∂B_R with outward radial derivative. Pull the physical TOTAL field back by Φ_f. It belongs to V_j and solves the exact variational problem

    a_f(u,v)=L_ε(v),
    a_f(u,v)=∫_(Ωj)[C_f∇u·∇conjugate(v)−k²J_f u conjugate(v)]
                            −<Λ_k γ_Ru,γ_Rv>,
    L_ε(v)=<∂r I_ε−Λ_kγ_R I_ε,γ_Rv>,                       (3.1)

where J_f=det DΦ_f and C_f=J_f(DΦ_f)^−1(DΦ_f)^−T. The right side is affine in ε and independent of f because Φ_f is the identity near the outer sphere.

Here a_0:V_j→V_j* is a bounded isomorphism. For clarity, its Fredholm foundation is the usual outgoing truncated exterior problem: use the coercive form ∫(|∇u|²+|u|²)−<Λ_iγu,γu>, where Λ_i is the decaying Yukawa DtN on the outer sphere. Its boundary contribution is nonnegative by the exterior Yukawa energy identity. The volume embedding is compact, and Λ_k−Λ_i:H1/2→H−1/2 is compact. The latter follows by subtracting the two exterior solutions with equal Dirichlet trace: the difference has zero boundary value, forcing in H¹, and hence H³ regularity on a smaller smooth collar, so its normal derivative gains regularity and is compact in H−1/2. Thus a_0 is Fredholm of index zero. A vector in its kernel extends across ∂B_R as an outgoing exterior solution with matching value and normal traces. Its complete inner Dirichlet trace is zero. The imaginary flux, Rellich, and connected-exterior continuation give zero. Fredholm index zero gives the stated isomorphism. These are the precise real-frequency exterior foundations also proved in staged C087 REQ3 AppendixA; no shell nonresonance assumption enters.

As maps of f in a sufficiently small X ball, J_f and C_f are real analytic into L∞. Indeed DΦ_f depends bounded-linearly on f, its determinant is polynomial, and the inverse is given by a convergent matrix Neumann series in L∞. Consequently a_f is analytic in bounded-operator norm V_j→V_j*. The operator inverse

    a_f^−1=[I+a_0^−1(a_f−a_0)]^−1 a_0^−1

is analytic in a fixed smaller ball by its Neumann series. Therefore u(f,ε)=a_f^−1 L_ε is analytic in f and affine in ε as a V_j-valued map. Its second f derivatives and its first f derivative for the incident-difference response are uniformly bounded on a smaller fixed ball. Taylor's integral formula proves

    ||u(f,ε)−u(0,0)−D_fu(0,0)f−ε∂εu(0,0)||_(H¹(Ωj))
        ≤C(||f||_X²+|ε| ||f||_X).                           (3.2)

Taking the fixed outer trace yields the SAME bound in H1/2(∂B_R). Because the pullback is the identity there, these are actual physical traces. The incident field is affine in ε, so its trace has zero remainder. Thus the remainder is the trace of an actual outgoing remainder FIELD on r>R, obtained by subtracting the reference scattered field and the two first variations from the actual scattered field.

For the difference of the two obstacles, denote this outgoing remainder by E and its unit-sphere outer trace by e_R(θ)=E(Rθ). Equations(3.2) and trace continuity give

    ||e_R||_(H1/2(S²))≤C(δ²+|ε|δ).                          (3.3)

All constants depend on the fixed reference geometry, k,R and chart, not on spherical degree or on a putative ε-dependent path. In particular the normalized far-field remainder also satisfies ||E∞||_(L²)≤C(δ²+|ε|δ), but (3.3) is the stronger physical estimate used below.

The distinction between material and Eulerian derivatives is essential here. For a fixed real graph direction f_j write V=E_j f_j, Φ_t=Id+tV, and u_t=U_t∘Φ_t, where U_t is the actual physical TOTAL field at fixed reference incidence I0. The analytic derivative dot u=∂_t u_t|_0 belongs to V_j and therefore has ZERO inner trace. The physical, or Eulerian, derivative is instead

    w=dot u−V·∇U0.                                        (3.4)

This identity follows by writing U_t=u_t∘Φ_t^−1 and differentiating on any fixed compact subset of the reference exterior. More explicitly, u_t=U0+t dot u+o(t) in H¹, U0 is smooth, and composition by Φ_t^−1 tends strongly to the identity in H¹ on a smaller compact subset. Differentiating the smooth reference term gives −V·∇U0; the composed t dot u term gives t dot u+o(t). Thus (3.4) is an actual compact-exterior H¹ derivative. Differentiating the physical Helmholtz equation against any fixed compactly supported test function gives (Δ+k²)w=0. On the inner sphere, V=f_jν and the tangential gradient of the identically zero reference trace vanishes. Hence the trace of (3.4) is

    γ_(rj)w=0−f_j ∂νU0=−f_j q_j.                         (3.5)

Near the outer sphere V=0 identically, so w=dot u there, including their outer value and normal traces. Differentiation of the exact transparent condition at fixed incidence consequently gives ∂r w=Λ_k γ_Rw, which identifies the outgoing exterior extension. Exterior Dirichlet uniqueness now identifies w with the physical outgoing solution used for the modal columns in section4. In particular, although (3.2) is first proved for the material pullback, its fixed-outer first variation is EXACTLY the outgoing Eulerian derivative with trace (3.5). This is the bridge that makes the whole-field remainder (3.3) and the modal boundary equations refer to the same physical derivative. The separately linear incident derivative is taken at f=0, where no change-of-coordinates correction is involved. This is also precisely the theorem of Kirsch1993DomainDerivative, Theorem2.1 and following Remarks(a),(b), DOI10.1088/0266-5611/9/1/005: on a bounded connected C² sound-soft obstacle in dimension2 or3, fixed k and plane incidence, every real C² boundary deformation has a far-field derivative equal to the outgoing Helmholtz response with trace −(deformation·ν)∂νU, with compact-exterior field convergence. R1 read that theorem's entire Section2 proof in `../R4/downloads/Kirsch_1993.txt`. Its real-deformation and connected-ball hypotheses hold here; linear integration gives the smooth radial Herglotz seed, and the incidence variation is separately linear. The stronger analytic remainder above is proved directly from (3.1), not imported from a first-derivative theorem.

## 4. Exact high-mode sensitivity of the two REAL controls

Let f_(a,ℓ),f_(b,ℓ) be the real coefficients against Z_ℓ. In an outgoing-coefficient equation, the real shape-derivative columns for the difference a minus b are

    −q_a/H_ℓ(A),       +q_b/H_ℓ(B).                          (4.1)

Indeed a sphere with boundary datum −q_j f_(j,ℓ) has outgoing coefficient −q_j f_(j,ℓ)/H_ℓ(kr_j). Different angular degrees do not mix in this reference derivative. Every nonlinear interaction of the actual deformed obstacles remains in E.

The outgoing coefficient of the reference plane response for sphere r_j is −c_ℓ j_ℓ(kr_j)/H_ℓ(kr_j). After multiplying by exp(iA), the exact full-data equality and its Taylor expansion therefore give, in each ℓ≥1,

    u_ℓ f_(a,ℓ)+v_ℓ f_(b,ℓ)=ε z_ℓ+η_ℓ,
    u_ℓ=−Q_a/H_ℓ(A),  v_ℓ=Q_b/H_ℓ(B),
    Q_a=M/a, Q_b=M/b,
    z_ℓ=exp(iA)c_ℓ[j_ℓ(A)/H_ℓ(A)−j_ℓ(B)/H_ℓ(B)],           (4.2)

where η_ℓ is, up to a sign and the unit phase exp(iA), the outgoing Hankel coefficient of E. Equality of full far fields justifies equality of outgoing coefficients, either by their fixed nonzero far-field multiplier or by Rellich outside R.

Regard (4.2) as a two-by-two REAL system. Put

    Δ_ℓ=j_ℓ(A)y_ℓ(B)−j_ℓ(B)y_ℓ(A).

Its determinant is Im(conjugate(u_ℓ)v_ℓ)=Q_aQ_b Δ_ℓ/(|H_ℓ(A)|²|H_ℓ(B)|²). In this convention Δ_ℓ is POSITIVE for all sufficiently large ℓ. The first-row norm of its inverse is exactly

    d_ℓ=|H_ℓ(A)|²|H_ℓ(B)|/(Q_a|Δ_ℓ|).                     (4.3)

Let f*_(a,ℓ) be the first real coordinate solving the exact unit-plane target (η_ℓ=0,ε=1). The two-wall real calculation gives

    f*_(a,ℓ)=−a sqrt(4π(2ℓ+1))/M
             ·[cos(A+ℓπ/2)j_ℓ(A)+sin(A+ℓπ/2)y_ℓ(A)].      (4.4)

This uses the actual plane coefficient, not an arbitrary residual direction. On one fixed parity and all sufficiently large ℓ,

    |f*_(a,ℓ)|≥sqrt(2ℓ+1)D_ℓ/(8k A^ℓ)≥c D_ℓ.             (4.5)

The cancellation-aware proof of (4.5) is reproduced in section5. The inverse formula implies the exact stability estimate

    |ε| |f*_(a,ℓ)|≤|f_(a,ℓ)|+d_ℓ|η_ℓ|.                    (4.6)

Low shell resonances make some low-degree real systems singular; they have no bearing on a system with sufficiently large ℓ. No uniform inverse on the full angular space, and no removal of the full E, is being assumed.

### Independent unequal-coefficient elimination

Root subsequently supplied the author note `phase_082/ROOT_APPROX_MODE_IDENTITY.md`; R1 read and checked it after deriving (4.2)–(4.6). It gives an equivalent direct audit that no exact-zero substitution is hidden in the inverse estimate. Write C for the phase-normalized incident coefficient, T_a,T_b for the two phase-normalized outgoing coefficients, and ξ_a,ξ_b for the real wall coefficients. Their ACTUAL linear boundary equations are C j_A+T_a H_A=−Q_a ξ_a and C j_B+T_b H_B=−Q_b ξ_b. Put ζ=T_a−T_b and D'=j_B y_A−j_A y_B=−Δ_ℓ. Multiplying their difference by H_B gives

    H_B ζ=C(j_B−j_A H_B/H_A)−Q_a ξ_a H_B/H_A+Q_b ξ_b.

The identities j_B−j_A H_B/H_A=iD'/H_A and Im(H_B/H_A)=−D'/|H_A|² therefore give the exact relation

    Im(H_B ζ)=D'/|H_A|²·[Re(C conjugate(H_A))+Q_a ξ_a].     (4.7)

The outer real control is retained and disappears only from this imaginary part because it is real. Setting C=ε exp(iA)c_ℓ and using the nonzero outgoing discrepancy ζ from the linearized equation yields precisely the bound (4.6), with discrepancy controlled by the actual Taylor remainder, rather than set to zero. This note is acknowledged as root author input; it carried no verification verdict. The physical outer-trace gain in section6 and the2/3 rate are separate R1 derivations.

## 5. Explicit Bessel estimates and determinant sign

The spherical recurrence f_(ℓ+1)=(2ℓ+1)f_ℓ/z−f_(ℓ−1), for f=j,y,H and ℓ≥1, follows from the radial equation and its standard initial functions. For a fixed z>0, set U_ℓ=z^(ℓ+1)|H_ℓ(z)|/D_ℓ. Since U0=1 and U1=sqrt(1+z²), the recurrence and the triangle inequality give

    U_(ℓ+1)≤U_ℓ+z²U_(ℓ−1)/[(2ℓ−1)(2ℓ+1)].

Taking successive maxima and using Σ_(ℓ≥1)1/((2ℓ−1)(2ℓ+1))=1/2 proves

    |H_ℓ(z)|≤K_z D_ℓ/z^(ℓ+1),
    K_z=sqrt(1+z²)exp(z²/2).                                (5.1)

For 0<A<1, the signed normalized recurrence for T_ℓ=A^(ℓ+1)(−y_ℓ(A))/D_ℓ has a minus sign, with T0=cos A and T1=cos A+A sin A. Strong induction using the same telescoping sum gives T_ℓ≥1/4. Hence

    −y_ℓ(A)≥D_ℓ/(4A^(ℓ+1)).                               (5.2)

Rodrigues integration by parts gives

    j_ℓ(z)=z^ℓ/(2^(ℓ+1)ℓ!)∫_(-1)^1 exp(izt)(1−t²)^ℓdt.

Its absolute value is at most z^ℓ/(2ℓ+1)!!. The exact weighted second moment is 1/(2ℓ+3). Since cos(zt)≥1−z²t²/2,

    j_ℓ(z)≥z^ℓ/(2ℓ+1)!!·[1−z²/(2(2ℓ+3))].                (5.3)

In particular j_ℓ(B)≥B^ℓ/[2(2ℓ+1)!!] for all sufficiently large ℓ. Combining (5.2)–(5.3),

    −j_ℓ(B)y_ℓ(A)≥B^ℓ/[8(2ℓ+1)A^(ℓ+1)],
    |j_ℓ(A)y_ℓ(B)|≤K_B A^ℓ/[(2ℓ+1)B^(ℓ+1)].

The ratio of the second bound to the first is at most 8K_B(A/B)^(2ℓ+1), tending to zero. Therefore for every ℓ beyond a fixed threshold,

    Δ_ℓ≥B^ℓ/[16(2ℓ+1)A^(ℓ+1)]>0.                          (5.4)

Substituting (5.1),(5.4) into (4.3) proves

    d_ℓ≤16 K_A²K_B(2ℓ+1)D_ℓ³/[Q_a A^(ℓ+1)B^(2ℓ+1)]
        ≤C C1^ℓ(1+ℓ)^p D_ℓ³                               (5.5)

for fixed positive constants C,C1 and a fixed polynomial power p (p=1 suffices after changing C). This independently verifies the proposed cubic-factorial far-residual sensitivity, including its determinant sign convention.

For (4.5), choose the fixed parity with |sin(A+ℓπ/2)|≥1/√2. The regular term cannot cancel the Neumann growth: for ℓ≥2,

    |cosφ j_ℓ(A)+sinφ y_ℓ(A)|
      ≥[1/(4√2)−A^(2ℓ+1)/((2ℓ+1)!!D_ℓ)]D_ℓ/A^(ℓ+1)
      ≥[1/(4√2)−1/45]D_ℓ/A^(ℓ+1)
      ≥D_ℓ/(8A^(ℓ+1)).                                    (5.6)

Equations(4.4),(5.6), a=A/k and M=√(4π) give exactly (4.5).

## 6. The physical outgoing remainder improves the rate

For every z>0 the exact spherical-Hankel modulus identity is

    z²|H_ℓ(z)|²=Σ_(j=0)^ℓ c_(ℓ,j)z^(−2j),
    c_(ℓ,j)=(ℓ+j)!(2j)!/[(ℓ−j)!(j!)² 2^(2j)]>0.             (6.1)

Here c_(ℓ,0)=1 and c_(ℓ,ℓ)=D_ℓ². For completeness, the finite outgoing polynomial obtained from H0=−i exp(iz)/z and the spherical recurrence makes the left side an even finite polynomial in z^−1 with constant coefficient1. If v=zH_ℓ then v''+(1−ℓ(ℓ+1)/z²)v=0. Thus w=|v|² satisfies

    w'''+4(1−ℓ(ℓ+1)/z²)w'+4ℓ(ℓ+1)w/z³=0.

Substituting that finite polynomial gives

    c_(ℓ,j+1)=(2j+1)(ℓ−j)(ℓ+j+1)c_(ℓ,j)/[2(j+1)],

which proves (6.1), positivity, and its final coefficient. Therefore the nonasymptotic bound

    |H_ℓ(z)|≥D_ℓ/z^(ℓ+1)                                  (6.2)

holds for all ℓ and every positive real z.

Project the actual outgoing remainder E on Z_ℓ outside the fixed sphere R. Its radial coefficient is η'_ℓ H_ℓ(kr). The trace coefficient is η'_ℓ H_ℓ(kR). Since η_ℓ in (4.2) differs from η'_ℓ by at most a unit phase/sign, equations(3.3),(6.2) give

    |η_ℓ|≤C(δ²+|ε|δ)(kR)^(ℓ+1)/D_ℓ.                       (6.3)

This factor 1/D_ℓ is a consequence of the actual outgoing PDE remainder. It would be unavailable for an arbitrary L² far-field error detached from a bounded physical trace. Combining (5.5),(6.3) gives

    d_ℓ|η_ℓ|≤C C2^ℓ(1+ℓ)^p D_ℓ²(δ²+|ε|δ).                 (6.4)

Also |f_(a,ℓ)|≤||f_a||_(L²(S²))≤Cδ. With (4.5)–(4.6), every sufficiently large degree on the selected parity obeys

    c |ε| D_ℓ ≤ Cδ+C C2^ℓ(1+ℓ)^p D_ℓ²(δ²+|ε|δ).            (6.5)

No angular mode has been omitted from the nonlinear remainder. Its bound is uniform in degree before choosing ℓ as a function of ε.

## 7. Exact exponent comparison and proof of the theorem

Suppose (1.1) holds along a sequence with η=|ε|→0 and δ≤C0η^γ, γ>2/3. On the fixed surviving parity choose the largest ℓ for which D_ℓ≤η^(−1/3). For small η this ℓ exceeds every fixed threshold above. The next same-parity degree has

    D_(ℓ+2)=(2ℓ+1)(2ℓ+3)D_ℓ>η^(−1/3),

so

    η^(−1/3)/[(2ℓ+1)(2ℓ+3)]<D_ℓ≤η^(−1/3).                 (7.1)

Moreover D_ℓ≥ℓ!≥(ℓ/e)^ℓ implies ℓ=o(log(1/η)). Consequently every fixed C^ℓ(1+ℓ)^q is η^(−o(1)). This is an elementary estimate of the selected integer degree, not an interchange of infinite series.

Divide (6.5) by ηD_ℓ. Equations(7.1) and δ≤C0η^γ bound its three right-hand contributions by constants times

    η^(γ−2/3−o(1)),
    η^(2γ−4/3−o(1)),
    η^(γ−1/3−o(1)),                                       (7.2)

respectively. All three tend to zero for γ>2/3, contradicting the positive constant on the left. This proves the sequence exclusion. If the asserted uniform ε0 for a fixed C0 failed, choosing a sequence ε→0 from its failures would give that contradiction, so the quantified version in section1 follows.

The originally proposed γ>3/4 calculation is also valid as a weaker result. If only ||E∞||_(L²)≤C(δ²+ηδ) is used, then |η_ℓ| has no 1/D_ℓ gain and (6.5) has D_ℓ³. Choosing D_ℓ≈η^(−1/4) gives the normalized exponents γ−3/4, 2γ−3/2 and γ−1/2, all positive for γ>3/4. The improvement to2/3 is justified specifically by the true outer-trace Taylor bound and outgoing continuation, not by changing the nonlinear remainder assumption silently.

## 8. Hostile checks, limitations, and original endpoint

The reference ε=0 radial same-data pair remains legal and nontrivial; the theorem explicitly requires ε≠0. Arbitrary low-mode resonant motions are allowed and enter δ; they cannot cancel a selected high-degree real system, while their nonlinear interactions are retained in the uniform remainder. Arbitrary nonaxisymmetric smooth graph components are also permitted. The selected zonal coefficient is merely one actual projection of the full data equation.

The result does not assume a path or differentiable return, and therefore goes beyond the preceding C¹ tangent obstruction. It excludes rates such as δ=O(|ε|^(3/4)) and O(|ε|), but not δ=O(|ε|^(1/2)), a critical2/3 rate, or slower approach. Finite-cutoff tangent matching remains possible at large cost; it does not contradict the exact full-data sequence exclusion.

Only a fixed neighborhood of this explicit auxiliary radial pair is considered. No arbitrary original pair is assumed connected to it. No statement about ε=1, a remote path, topology-changing limits, or the original full-class uniqueness alternative follows. The first open physical arrow is to control an exact continuation outside this excluded cusp, or derive a static original-plane obstruction independent of the auxiliary seed.

## 9. Reproducibility and proof status

The proof uses fixed-domain variational inversion, exact real two-wall modal algebra, Rodrigues, a spherical recurrence and its positive modulus polynomial, and an explicit integer-degree selection. The primary shape derivative source is fully stated in section3 and was read with its complete proof. Native theorem search was executed and its raw result is saved; none of its unrelated returns is imported. No numerical campaign, solver, installation, verifier, descendant or formalization was used. Exact symbolic/rational checks of the exponent identities and coefficient recurrences are preserved separately; they support algebra, not a numerical certificate of the theorem.

Terminal verdict for this bounded author result: CHECKPOINT.


---
# Complete carrying module: tasks/R1/ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md

# A legal nonlinear one-step correction in the actual radial-plus-plane system

Version3. Both frozen earlier versions are preserved byte-for-byte. This version adds an admissible C-infinity limiting-pair qualification to the conditional iteration discussion in section7; the finite-step theorem is unchanged. All nonlinear-field dependencies below refer specifically to `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, including its explicit material-to-Eulerian derivative bridge.

AUTHOR_RESEARCH, independently unverified. RH_MODE=RETHLAS_ONLY. This proof is a complementary quantitative construction to the frozen local2/3 rate barrier; it is not an exact same-data counterpair and does not reach the original pure-plane endpoint.

## 1. Exact selected statement

Use the fixed k,d and explicit high-E radial seed of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`: M=√(4π), 0<A<5/6, B=A+2π, a=A/k, b=B/k, I0=M j0(k|X|), Iε=(1−ε)I0+εp_d. The reference balls have the same actual radial scattered field, and their actual normal derivatives are q_a=M exp(−iA)/a and q_b=M exp(−iA)/b.

Fix m≥5, α∈(0,1) and X=C^(m,α)(S²;R). For every sufficiently small real ε≠0 there are EXPLICIT real finite-harmonic graph functions f_a(ε),f_b(ε) defining positive nested complete smooth radial-graph obstacles with connected exteriors, such that for every τ>0,

    ||f_a(ε)||_X+||f_b(ε)||_X ≤ Cτ |ε|^(3/4−τ),             (1.1)
    ||F_a(f_a(ε),ε)−F_b(f_b(ε),ε)||_(L²(S²))
                            ≤ Cτ |ε|^(3/2−τ).              (1.2)

Here F_j is the complete complex far field of the ACTUAL physical sound-soft response to the full Iε. The constants and smallness threshold may depend on τ and the fixed chart. No incoming mode is truncated. The ratio of this residual to the reference pair's residual tends to zero. For all sufficiently small ε the constructed residual is nevertheless nonzero, by the frozen2/3 rate barrier.

The construction and estimates are analytic, with no PDE solver or numerical residual substituted for the actual response. They establish one genuine local nonlinear contraction of the residual, not an exact nonlinear root, an iterative convergence result or a path to ε=1.

## 2. Explicit finite correction

Let P_ℓ denote the Legendre polynomial relative to the original axis d. The actual incident derivative p_d−I0 has coefficients

    α_ℓ=(2ℓ+1)i^ℓ−M·1_(ℓ=0)

multiplying j_ℓ(kr)P_ℓ(θ·d). Define C_ℓ=exp(iA)α_ℓ and the real radial combination

    w_ℓ(z)=Re(C_ℓ)j_ℓ(z)+Im(C_ℓ)y_ℓ(z).

For an integer N≥1 set

    h_a^N(θ)=−a/M Σ_(ℓ=0)^N w_ℓ(A)P_ℓ(θ·d),
    h_b^N(θ)=−b/M Σ_(ℓ=0)^N w_ℓ(B)P_ℓ(θ·d).                (2.1)

These are real smooth normal graph directions. In each retained degree choose the common outgoing first-variation coefficient

    t_ℓ=−i exp(−iA) Im(C_ℓ).

Then exp(iA)[α_ℓj_ℓ+t_ℓH_ℓ]=w_ℓ is real at both walls, and its boundary values equal −exp(iA)q_j times the specified real velocity coefficients in (2.1). Exterior uniqueness on each reference ball identifies this with its actual physical first variation. Thus the two full far-field derivatives agree exactly in degrees≤N.

This choice is allowed at every shell-resonant degree as well: it selects the zero parameter in the exact real endpoint-matrix kernel, rather than projecting away that kernel. All other possible resonant motions remain unneeded choices. Degrees>N have zero wall velocity, but the original incident derivative and its full physical responses in those degrees remain.

## 3. A complete upper bound on the real graph control

Put D_ℓ=(2ℓ−1)!!. The elementary spherical recurrence estimate from the frozen proof gives, for every fixed z>0,

    |H_ℓ(z)|≤K_z D_ℓ/z^(ℓ+1),
    K_z=sqrt(1+z²)exp(z²/2).                                 (3.1)

Since w_ℓ(z)=Re(C_ℓ conjugate(H_ℓ(z))), its absolute value is at most |α_ℓ||H_ℓ(z)|. The actual plane coefficient satisfies |α_ℓ|≤C(1+ℓ), including the altered constant degree.

Here is an elementary sufficient graph-norm estimate without a hidden uniform harmonic bound. Write P_ℓ as a polynomial in μ. Its coefficient absolute sum S_ℓ obeys S_(ℓ+1)≤2S_ℓ+S_(ℓ−1), by the Legendre recurrence, with S0=S1=1. Thus S_ℓ≤3^ℓ. The coefficient absolute sum of its rth derivative is at most ℓ^r3^ℓ. Since μ=θ·d has bounded derivatives in a finite smooth sphere atlas, the chain rule gives

    ||P_ℓ(θ·d)||_(C^(m+1)(S²))≤C_m 3^ℓ(1+ℓ)^(m+1).

On compact S² the C^(m+1) norm bounds C^(m,α), so this estimate also bounds X. Combining it with (2.1),(3.1), summing finitely many terms, using D_ℓ≤D_N, and increasing fixed constants gives

    ||h_a^N||_X+||h_b^N||_X ≤ C K^N(1+N)^p D_N              (3.2)

for fixed C,K≥1 and a fixed integer p. In particular this is an upper estimate in the TRUE real graph chart needed by the nonlinear remainder. It is not merely a modal L² bound or a freely prescribed complex loading.

## 4. The complete omitted actual plane-response tail

In a degree ℓ>N the actual first wall velocities vanish. The outgoing reference-ball plane-response coefficient is therefore

    t_(j,ℓ)=−(2ℓ+1)i^ℓ j_ℓ(kr_j)/H_ℓ(kr_j).

The exact bounds |j_ℓ(z)|≤z^ℓ/(2ℓ+1)!! and |H_ℓ(z)|≥D_ℓ/z^(ℓ+1) give

    |t_(a,ℓ)−t_(b,ℓ)|
        ≤[A^(2ℓ+1)+B^(2ℓ+1)]/D_ℓ²
        ≤C K0^ℓ/D_ℓ².                                    (4.1)

These estimates were proved in the frozen rate proof by Rodrigues and the exact positive Hankel modulus polynomial. No large-degree asymptotic error is omitted.

The normalized far-field multiplier has modulus4π/k and the Legendre squared norm is4π/(2ℓ+1). Hence Parseval gives a squared tail bounded by a constant times

    Σ_(ℓ>N) K0^(2ℓ)/[(2ℓ+1)D_ℓ^4].                         (4.2)

The ratio of successive positive summands is at most K0²/(2ℓ+1)^4 and is eventually≤1/2. Thus, after enlarging constants to cover a fixed initial range,

    ||D_shape Δ(0,0)(h_a^N,h_b^N)+∂εΔ(0,0)||_(L²)
                        ≤C K1^N/D_N²,                     (4.3)

where Δ=F_a−F_b. Every degree>N is included in this convergent tail. Equation(4.3) does not replace the incident plane by its finite angular truncation.

## 5. Actual nonlinear recomputation and legal step

Define η=|ε| and choose N=N(η) to be the largest integer with

    D_N≤η^(−1/4).

For small η this integer tends to infinity, and

    η^(−1/4)/(2N+1)<D_N≤η^(−1/4),
    N=o(log(1/η)).                                         (5.1)

The last assertion follows from D_N≥N!≥(N/e)^N. Therefore every fixed K^N(1+N)^p is η^(−o(1)). Set the ACTUAL graph functions to

    f_a(ε)=ε h_a^(N(η)),      f_b(ε)=ε h_b^(N(η)).           (5.2)

Equation(3.2) proves δ(ε)≤η^(3/4−o(1)), which means exactly (1.1). In particular δ→0 in C² as well as X. For sufficiently small η,

    ||f_a||∞<a/2,
    ||f_a||∞+||f_b||∞<(b−a)/2.

Thus both radial graphs are positive and separated. Each is a complete embedded C-infinity sphere because it is a finite harmonic graph; its interior is bounded and its exterior is connected. The two obstacles remain distinct, since their radial gap is positive. No singular, unbounded, or limiting material replaces these actual finite graphs.

Apply the fixed-domain analytic field map of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section3, to these ACTUAL deformed obstacles. That proof gives a uniform physical Taylor remainder, first in the field trace and then in the normalized full far-field L² norm:

    Δ(f,ε)=D_shapeΔ(0,0)f+ε∂εΔ(0,0)+R(f,ε),
    ||R(f,ε)||_(L²)≤C(δ²+ηδ).                              (5.3)

The physical derivative in (5.3) is precisely the one used in (2.1). To make that identification explicit, if Φ_t=Id+tE_j h_j and u_t=U_t∘Φ_t is the material pullback, then γ_inner dot u=0 while w=dot u−(E_j h_j)·∇U0 has γ_inner w=−h_jq_j and solves the outgoing homogeneous Helmholtz equation. The extension E_j is identically zero near the fixed outer sphere, so w=dot u there. Therefore the analytic pullback Taylor estimate and its outer-field/far-field remainder use the same physical Eulerian solution whose real boundary coefficients were matched in section2. These identities and the compact-exterior differentiation argument are proved in the cited version2, equations(3.4)–(3.5); no zero-trace material derivative is substituted for the physical boundary derivative.

The radial reference difference Δ(0,0) is exactly zero. Equations(4.3),(5.2),(5.3) therefore recompute the TRUE nonlinear full residual with the bound

    ||Δ(f(ε),ε)||_(L²)
        ≤η C K1^N/D_N²+Cδ²+Cηδ
        ≤η^(3/2−o(1))+η^(3/2−o(1))+η^(7/4−o(1)).           (5.4)

For every τ>0 this gives (1.2), after increasing constants and decreasing the smallness threshold. No simulated residual or formal Newton step is used in (5.3)–(5.4): (5.3) is an estimate for the actual outgoing physical solutions, uniform throughout the fixed graph neighborhood.

## 6. Strict contraction and simultaneous nonzero residual

At the undeformed pair, exact linearity in incidence and the common radial response give

    Δ(0,ε)=ε P,
    P=F_(B_a)(p_d)−F_(B_b)(p_d).

Here P is nonzero. For a sufficiently large degree the determinant j_ℓ(A)y_ℓ(B)−j_ℓ(B)y_ℓ(A)>0, proved explicitly in the frozen rate argument; hence j_ℓ(A)/H_ℓ(A) differs from j_ℓ(B)/H_ℓ(B). The actual plane coefficient is nonzero in that degree, so the corresponding far-field difference coefficient is nonzero. Consequently ||Δ(0,ε)||=η||P|| with ||P||>0.

Taking any τ<1/2 in (1.2) gives

    ||Δ(f(ε),ε)||/||Δ(0,ε)||≤Cτ η^(1/2−τ)→0.              (6.1)

Thus this is an actual strict nonlinear residual contraction for all sufficiently small η.

It cannot silently be an exact root. Choose, for example, τ=1/24 in (1.1): then δ≤Cη^(17/24), and17/24>2/3. The frozen nonlinear rate barrier excludes exact full-data equality in this graph neighborhood for all sufficiently small η. Hence the constructed residual is strictly positive even though it obeys (1.2).

## 7. Why no iterative or original endpoint follows

The reference modal system is diagonal only because the current seed is radial. After the first correction the actual geometry is nonspherical. No uniformly controlled real inverse for its new two-wall derivative, nor a uniform lower bound on the relevant singular directions, has been supplied. The new residual is also not the original plane target direction for which the finite correction was explicitly designed. Reusing its data-specific coefficient cancellation as if it applied to an arbitrary later residual would be false reasoning.

More sharply, an iteration converging in the same C^(m,α) chart to an admissible C-infinity limiting pair, with total graph size O(η^γ), γ>2/3, and with full residual tending to zero would contradict the proven local static barrier. The smooth-limit qualification is necessary for this invocation of the stated barrier: C^(m,α) convergence alone does not preserve C-infinity regularity. The actual far-field map is continuous in this chart by section5's analytic construction, so under the stated qualification the residual limit is the far-field difference of that admissible smooth limiting pair. Therefore any proposed such scheme must fail at least one of uniform correction control, convergence, the claimed residual limit, or the retained graph-size estimate. This argument does not identify an actual divergent sequence; it identifies the exact missing implication that a putative convergence proof would have to address.

The first unproved arrow is: control subsequent ACTUAL nonspherical two-wall residual corrections in a way that preserves admissibility and converges to full data equality, while escaping the excluded local size bound. The present one-step estimate does not establish that arrow. Moreover the incidence remains Iε with small ε, not the original p_d at ε=1. No continuation in ε to that endpoint, compactness, or original counterpair follows.

## 8. Dependencies and reproducibility

The real finite correction, fixed graph analyticity and outgoing-transfer bounds are fully proved in this R1 packet. The earlier complete physical shape derivative dependency is Kirsch1993DomainDerivative, Theorem2.1 and Remarks(a),(b), DOI10.1088/0266-5611/9/1/005, stated and context-checked in the frozen nonlinear proof after reading its full primary proof. No new external theorem is needed here. The exact original k,d and amplitude-one plane are unchanged inside the incident mixture.

To reproduce, use (2.1) as the finite real graph directions, choose N by (5.1), and apply the exact factorial and analytic-remainder bounds. There is no solver-dependent or floating-point claim. No original terminal theorem, independent fresh verification, or formalization is claimed.

Terminal verdict for this bounded author result: CHECKPOINT.


---
# Complete carrying module: tasks/R1/ACTUAL_RESONANT_RESIDUAL_PROOF.md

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


---
# Complete carrying module: tasks/R1/FINITE_CUTOFF_COST_ADDENDUM.md

# Data-specific real wall-control cost at the radial physical seed

AUTHOR_RESEARCH, independently unverified. RH_MODE=RETHLAS_ONLY. This new addendum preserves the preceding R1 interface packet unchanged. It answers the root's reallocation to a quantitative finite-cutoff calculation. No original uniqueness theorem or original-plane same-data counterpair is claimed.

## 1. Exact selected statement

Fix k>0, d∈S², an integer m≥1, a real amplitude A>0 and 0<x<1. Put a=x/k, b=(x+mπ)/k, y=kb and

    I0(X)=A j0(k|X|),
    U0(r)=A exp(−ix) sin(kr−x)/(kr),
    I_t=(1−t)I0+t p_d,     p_d(X)=exp(ik X·d).

U0 is the actual common total field of the two sound-soft balls B_a and B_b under I0. Consider arbitrary real smooth normal velocities h_a,h_b of both walls and the actual first total-field variations v_a,v_b for this incident family. Let N be an integer. Assume only that their scattered far-field derivatives have equal spherical-harmonic projections in every degree 0≤ℓ≤N. This is a finite first-order equality; it is not an equality of the original measured full data.

For each ℓ≤N satisfying ℓ(ℓ+1)>y², let η_(a,ℓ) be the coefficient of P_ℓ(θ·d) in the rotational average of h_a about d. Then

    η_(a,ℓ)=−a(2ℓ+1)/A [cos(x+ℓπ/2)j_ℓ(x)
                                      +sin(x+ℓπ/2)y_ℓ(x)].       (1.1)

Choose one fixed parity P such that |sin(x+ℓπ/2)|≥1/√2 for all ℓ in P. Such a parity exists because its two squared values are sin²x and cos²x. For every ℓ in P with 2≤ℓ≤N and ℓ(ℓ+1)>y²,

    |η_(a,ℓ)| ≥ a(2ℓ+1)(2ℓ−1)!!/(8A x^(ℓ+1)).                 (1.2)

With the unit-sphere pullback Sobolev norm defined by

    ||h||_(H^s(S²))²=Σ_(ℓ,r)(1+ℓ(ℓ+1))^s |<h,Y_(ℓ,r)>|²,

for any real s≥0,

    ||h_a||_(H^s(S²))² ≥ π/(16 A² k²)
      ·Σ_(ℓ∈P, ℓ≤N, ℓ≥2, ℓ(ℓ+1)>y²)
         (2ℓ+1)(1+ℓ(ℓ+1))^s [(2ℓ−1)!!]²/x^(2ℓ).              (1.3)

In the C088 seed A=√(4π), the coefficient is 1/(64k²). A single surviving degree gives

    ||h_a||_(H^s(S²)) ≥ sqrt(2ℓ+1)(1+ℓ(ℓ+1))^(s/2)
                          ·(2ℓ−1)!!/(8k x^ℓ).                 (1.4)

All shell Dirichlet resonances are retained exactly. They are described by the two-by-two endpoint matrix in section4 and cannot cancel a nonresonant high-degree term in (1.3). For every finite N the projected first-order matching condition is attainable by some pair of real smooth finite-harmonic velocities; therefore this cost statement is not vacuous.

## 2. Actual seed, shape derivative and dependencies

The identity

    U0=I0−A exp(−ix)sin(x) exp(ikr)/(kr)

proves that its scattered part is outgoing. U0 vanishes at both a and b. Exterior Dirichlet uniqueness therefore identifies it with the actual total field for each ball. Its whole physical normal derivatives are

    q_a=A exp(−ix)/a,
    q_b=A exp(−ix)(−1)^m/b.                                  (2.1)

The original fixed k,d and coefficient-one p_d appear in the incident derivative p_d−I0. The incident seed I0 is explicitly auxiliary; the geometry is not substituted for the arbitrary original pair.

The shape derivative theorem used here has the following precise scope. For a bounded connected C² sound-soft obstacle in dimension two or three, fixed k>0 and plane incidence, and a real C² boundary deformation vector field H, the derivative of its far field is the far field of the outgoing solution w of (Δ+k²)w=0 in the reference exterior with w=−(H·ν)∂νU on the complete reference wall. The field difference quotients converge on fixed compact exterior subsets; the following remarks give the corresponding Frechet formulation. Source: Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems9 (1993),81–96, DOI10.1088/0266-5611/9/1/005; paper_id=Kirsch1993DomainDerivative; theorem_id=Theorem2.1 and following Remarks(a),(b); no arXiv id. R1 read the complete extracted Section2 proof at `../R4/downloads/Kirsch_1993.txt`, lines95–394, including the real deformation convention and pullback of the fixed truncated exterior variational problem. The geometry here consists of smooth connected balls, so the theorem's exact hypotheses hold.

Integrating that result against the smooth constant angular density gives the radial Herglotz seed. Boundedness of the reference exterior response and the compact angular parameter justify the integration. Changing incidence adds its actual linear response. Thus the actual total variations satisfy

    v_j=p_d−I0+s'_j,       v_j|_(r_j)=−h_j q_j,                (2.2)

where only s'_j is outgoing. This is a consequence of the real physical wall deformation; no arbitrary complex boundary load is introduced. The relevant exterior foundations and normalized expansions also appear with complete proofs in staged C087 REQ3 AppendixA, already read by R1.

The elementary spherical recurrence used below is f_(ℓ+1)=(2ℓ+1)f_ℓ/z−f_(ℓ−1), for f=j or y and ℓ≥1. It follows from the radial equation and the initial functions j0=sin z/z, y0=−cos z/z, j1=sin z/z²−cos z/z, y1=−cos z/z²−sin z/z. These formulas and their recurrence can equivalently be obtained by differentiating the radial equation's raising operator; NIST DLMF10.51.1 records the same identity. The integral representation used in section5 is derived there from Rodrigues and agrees with DLMF10.54.1. These official sources were checked; the needed estimates are proved here, not imported as asymptotic black boxes.

## 3. Why finite data matching forces the stated actual mode

Average the two variations and the two real velocities around the axis d. Averaging preserves both reference balls, the actual radial q constants, outgoingness, and equality of their selected far-field harmonics. It is an orthogonal projection in every displayed Sobolev norm and imposes no symmetry restriction on the original velocities.

Use the complete plane expansion

    p_d(rθ)=Σ_(ℓ≥0)(2ℓ+1)i^ℓ j_ℓ(kr)P_ℓ(θ·d).

This follows by projecting exp(ikrμ) against P_ℓ and using Rodrigues integration by parts; no truncated replacement of the actual incidence is made. The subtraction −I0 changes only ℓ=0.

For 1≤ℓ≤N, equality of the two far-field coefficients implies equality of their outgoing Hankel coefficients, because the nonzero outgoing multiplier is (−i)^(ℓ+1)/k. Denote this common coefficient by t_ℓ. The genuine reference first-variation coefficient is therefore

    v_ℓ(r)=(2ℓ+1)i^ℓ j_ℓ(kr)+t_ℓ h_ℓ^(1)(kr),              (3.1)

with the same expression on both walls. Put C_ℓ=(2ℓ+1)exp(ix)i^ℓ and T_ℓ=exp(ix)t_ℓ. Since h_ℓ^(1)=j_ℓ+i y_ℓ,

    Im(exp(ix)v_ℓ)=(Im C_ℓ+Im T_ℓ)j_ℓ+Re T_ℓ y_ℓ.         (3.2)

The reality of BOTH normal velocities, together with (2.1)–(2.2), makes (3.2) zero at both a and b. For ℓ(ℓ+1)>y² it is identically zero: a nonzero radial Dirichlet solution R on [a,b] would obey

    ∫[r²|R'|²+ℓ(ℓ+1)|R|²]dr
        =k²∫r²|R|²dr ≤y²∫|R|²dr,

which is impossible. Independence of j_ℓ,y_ℓ then forces

    Re T_ℓ=0,     Im T_ℓ=−Im C_ℓ,
    t_ℓ=−i exp(−ix)(2ℓ+1)sin(x+ℓπ/2).                     (3.3)

Substitution into (3.1) gives the REAL normalized coefficient

    exp(ix)v_ℓ(r)=(2ℓ+1)[cos(x+ℓπ/2)j_ℓ(kr)
                                      +sin(x+ℓπ/2)y_ℓ(kr)].

At r=a, division by exp(ix)q_a=A/a gives exactly (1.1). At r=b the corresponding real velocity coefficient is

    η_(b,ℓ)=−(−1)^m b(2ℓ+1)/A
                      ·[cos(x+ℓπ/2)j_ℓ(y)+sin(x+ℓπ/2)y_ℓ(y)].

There is no independent complex choice of q or boundary load in either formula.

## 4. Exact retention of every resonant degree

In any fixed REAL spherical-harmonic basis, let α_(ℓ,r) be the incident derivative's coefficient multiplying j_ℓ, C=exp(ix)α and T=exp(ix)t. In degree zero α includes the subtraction of I0. Set z=Im C+Im T and u=Re T. The exact condition on the imaginary normalized field is

    M_ℓ (z,u)^T=0,
    M_ℓ=[[j_ℓ(x),y_ℓ(x)],[j_ℓ(y),y_ℓ(y)]].                 (4.1)

No row of this matrix is zero, because the real Wronskian j_ℓ y'_ℓ−j'_ℓ y_ℓ=1/z² forbids simultaneous zeros. If det M_ℓ≠0, then z=u=0 and (3.3) follows. If det M_ℓ=0, select any nonzero real vector (J_ℓ,Y_ℓ) in its one-dimensional kernel. Every solution is

    T=−i Im C+τ_(ℓ,r)(Y_ℓ+iJ_ℓ),     τ_(ℓ,r) real.         (4.2)

Its REAL normalized wall coefficient is

    Re C·j_ℓ+Im C·y_ℓ+τ_(ℓ,r)(Y_ℓ j_ℓ−J_ℓ y_ℓ).          (4.3)

The corresponding imaginary part is τ_(ℓ,r)(J_ℓ j_ℓ+Y_ℓ y_ℓ), the genuine radial Dirichlet eigenfunction. Each of the 2ℓ+1 real angular modes has its own real parameter. Equations(4.1)–(4.3) retain the FULL shell E, including all nonradial resonances. The energy argument only says that resonances cannot occur when ℓ(ℓ+1)>y². Orthogonality of distinct degrees prevents the retained low-mode parameters from reducing the high-degree lower bound.

For R4's explicit high-E seed, take

    L0=2π, s0=(−15+sqrt(40L0²−375))/4,
    x=(−L0+sqrt(L0²+4s0))/2, y=x+L0.

Since 3<π<22/7 and π²<10, 0<s0<5, and x(x+L0)=s0 gives 0<x<5/6<1. Thus y<299/42 and y²<56; every degree ℓ≥7 is nonresonant. The shell has at least the radial and all degree-three modes: with P(z)=z³+6iz²−15z−15i and h3(z)=exp(iz)P(z)/z⁴,

    Im(P(y)conjugate(P(x)))
      =−(y−x)[6(xy)²+45xy+225−15(y−x)²]=0

because xy=s0 and 2s0²+15s0+75−5L0²=0. Since exp(i(y−x))=1, the degree-three Dirichlet determinant vanishes. The Wronskian makes its radial eigenfunction nonzero, giving all seven independent degree-three modes in addition to the radial one. Other low-degree resonances, if any, are also retained; no exhaustion statement is made.

## 5. An explicit factorial lower bound, proved without asymptotic error

Let 0<x<1, and define

    T_ℓ=x^(ℓ+1)(−y_ℓ(x))/(2ℓ−1)!!,

with (−1)!!=1. The initial functions give T0=cos x and T1=cos x+x sin x. The recurrence gives

    T_(ℓ+1)=T_ℓ−x² T_(ℓ−1)/[(2ℓ−1)(2ℓ+1)],   ℓ≥1.        (5.1)

We prove by strong induction that 0<T_ℓ≤T1 for all ℓ and T_ℓ≥T1/2 for ℓ≥1. The first two terms are positive and T0≤T1. If the assertion holds through ℓ, telescope (5.1):

    T_(ℓ+1)=T1−x² Σ_(j=1)^ℓ T_(j−1)/[(2j−1)(2j+1)]
       ≥T1[1−x² Σ_(j=1)^ℓ 1/((2j−1)(2j+1))]
       >T1(1−x²/2)>T1/2.

The sum is (1−1/(2ℓ+1))/2<1/2. Positivity of the subtracted term in (5.1) also gives T_(ℓ+1)≤T_ℓ≤T1, closing the induction. Since cos x≥1−x²/2>1/2, this proves the explicit uniform bound

    −y_ℓ(x)≥(2ℓ−1)!!/(4x^(ℓ+1))  for all ℓ≥0.             (5.2)

Next, Rodrigues integration by parts gives

    j_ℓ(x)=x^ℓ/(2^(ℓ+1)ℓ!) ∫_(-1)^1 exp(ixt)(1−t²)^ℓ dt.

Taking absolute values and evaluating the elementary beta integral (or integrating it recursively) yields

    |j_ℓ(x)|≤x^ℓ/(2ℓ+1)!!.                                (5.3)

For a surviving parity put φ=x+ℓπ/2, so |sinφ|≥1/√2. For ℓ≥2, set D_ℓ=(2ℓ−1)!!/x^(ℓ+1). Then (5.2)–(5.3) imply

    |cosφ j_ℓ(x)+sinφ y_ℓ(x)|
      ≥[1/(4√2)−x^(2ℓ+1)/((2ℓ+1)!!(2ℓ−1)!!)]D_ℓ
      ≥[1/(4√2)−1/45]D_ℓ
      ≥D_ℓ/8.                                             (5.4)

For the last inequality one may use √2<3/2, giving 1/(4√2)−1/45>1/6−1/45=13/90>1/8. This controls the actual real cancellation between the regular and Neumann parts. It is not just a magnitude bound on one term. Equation(1.2) follows from (1.1).

## 6. Sobolev cost and a cutoff-only lower bound

The Legendre norm is ∫S²|P_ℓ(θ·d)|²dθ=4π/(2ℓ+1). Orthogonality, and contractivity of rotational averaging, therefore give

    ||h_a||_(H^s(S²))²≥Σ_(selected ℓ)
          4π/(2ℓ+1)(1+ℓ(ℓ+1))^s |η_(a,ℓ)|².

Substituting (1.2) and a=x/k proves (1.3). For the exact R4 high-E seed and A=√(4π), N≥8 ensures that the largest surviving parity degree ℓ_N≤N obeys ℓ_N≥N−1≥7. Hence

    ||h_a||_(H^s(S²))≥sqrt(2ℓ_N+1)(1+ℓ_N(ℓ_N+1))^(s/2)
                           ·(2ℓ_N−1)!!/(8k x^(ℓ_N)).       (6.1)

In particular, a simple completely x-independent version is

    k||h_a||_(L²(S²))≥sqrt(2N−1)(2N−3)!!/8,   N≥8.         (6.2)

This lower bound uses only x<1 and ℓ_N≥N−1. It is weaker than (6.1), but convenient for exact finite-cutoff cost comparisons. Factorial divergence follows already from (2ℓ−1)!!≥ℓ!≥(ℓ/e)^ℓ, the latter inequality following by integrating log t between1 andℓ. The bound is data-specific: the forced factor (2ℓ+1)i^ℓ is precisely the original coefficient-one plane's angular coefficient.

Physical surface L² norms can be recovered by ||h_a||_(L²(Γa))=a||h_a||_(L²(S²)). The displayed norms are pullbacks to the fixed unit sphere, the usual graph-coordinate convention; no unnoticed area factor is suppressed.

## 7. Finite-cutoff feasibility with actual real velocities

The lower bound is not a disguised impossibility claim for finite N. For each degree ℓ≤N and each real angular basis vector, let C=exp(ix)α be its actual incident derivative coefficient. Choose T=−i Im C, including the resonant degrees (this is τ=0 in (4.2)). The normalized total coefficient is then the real radial combination Re C·j_ℓ+Im C·y_ℓ on both walls. Define real wall coefficients by dividing its negative by exp(ix)q_a=A/a and exp(ix)q_b=(−1)^m A/b. Use these finitely many coefficients and zero velocities in degrees above N. This produces actual real smooth wall velocities.

Solve the two genuine reference exterior first-variation problems (2.2). On a sphere each degree decouples. For ℓ≤N, the chosen outgoing coefficient satisfies its exact physical boundary value, so exterior uniqueness in that mode identifies it with the actual solution. Therefore both actual far-field derivatives agree through degree N. Degrees above N are the actual zero-wall-velocity responses to the full incident derivative; they have not been deleted or replaced by zero incident data.

For each fixed N the real radial graphs r_j+t h_j(θ) are complete C-infinity embedded spheres for all sufficiently small positive t, with positive radii and a positive gap. For example t·max(||h_a||∞,||h_b||∞)<min(a/2,(b−a)/4) suffices for positivity and nesting. These graph obstacles are bounded and have connected exteriors. This establishes legal local graph realizability of the finite tangent data, not exact nonlinear equality of even the finite measured projections for t>0.

## 8. Nonlinear interpretation and first remaining arrow

The calculation proves that exact matching of progressively more actual plane-wave derivative modes has no uniformly bounded real inner-wall control in any of the displayed Sobolev norms. All allowed resonant parameters and all nonaxisymmetric velocity components remain available, but cannot cancel this cost. If one insists on a fixed small graph-displacement budget for the straight first-order step t h_j, then t must shrink at least inversely with its actual control norm. For instance L²≤sqrt(4π)L∞ and (6.2) force a corresponding small scale for remaining within a prescribed C0 graph neighborhood.

For every fixed N, however, some positive legal step exists. There is no uniform nonlinear remainder estimate as N grows in this proof. Finite first-order agreement is not finite exact agreement, and neither is full far-field agreement. The bound does not exclude nondifferentiable, non-Lipschitz, higher-order-flat, or remote paths, nor a distinct original pair unrelated to this seed. It supplies no compactness theorem and no convergence to an admissible final geometry.

First unproved arrow for a construction based on this seed: obtain an exact nonlinear same-data continuation toward the coefficient-one plane with controlled admissible geometry despite the divergent real first-order correction cost, or prove a static obstruction that does not assume such a differentiable continuation. No such arrow is closed here.

## 9. Reproduction and evidence grade

Reproduce (3.3) from the two real wall conditions; retain the entire kernel of (4.1); check the elementary positive recurrence argument and Rodrigues bound; then project the real velocity onto the actual plane's zonal harmonics. `finite_cost_exact_checks.py` and its saved output contain exact rational checks of the telescoping coefficients and the squared cutoff lower bound, not a floating scattering solve. No solver, external paid model, installation, verifier or formalization was used. The theorem-search raw return is saved beside this addendum and supplied no imported result.

Terminal verdict for this bounded addendum: CHECKPOINT.


---
# Complete carrying module: tasks/R3/RESONANT_SCHUR_ADDENDUM.md

# C088 R3 follow-through: the full leading resonant block has rank seven, not eight

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH and exact rational interval computation; independently unverified. This separate addendum preserves the earlier normal-test packet. Original target UNRESOLVED. It tests the actual local Newton block proposed after R1's finite-cutoff correction, not a substitute finite-moment inverse problem.

## 1. Fixed physical seed and conventions

Write A=√(4π), T=2π, s=(−15+√(40T²−375))/4,

    x=(−T+√(T²+4s))/2,  y=x+T,  a=x/k,  b=y/k.

The two obstacles are the complete concentric balls B_a,B_b. The auxiliary seed incidence and actual common total field are

    I0(X)=A j0(k|X|),
    U0(r)=A e^(−ix) sin(kr−x)/(kr),
    q_a=A e^(−ix)/a,  q_b=A e^(−ix)/b.

The original unit plane enters as J=p_d−I0 and Iε=I0+εJ. Only the scattered part is outgoing. Let Δ_I(h_a,h_b) be the complete far-field difference F_b−F_a of the real radial graph obstacles r=a+h_a(θ), r=b+h_b(θ), both illuminated by the same I. The angular far-field normalization may be the C087 one; modewise multiplication by its nonzero outgoing factors does not affect the ranks below.

For finite L≥6, h=h^L is precisely R1's real correction with zero resonant parameters. Its zonal Legendre coefficients are

    h_jℓ=−r_j/A [Re(Cℓ)jℓ(kr_j)+Im(Cℓ)yℓ(kr_j)],  ℓ≤L,
    h_jℓ=0, ℓ>L,
    Cℓ=e^(ix)αℓ,
    α0=1−A,  αℓ=(2ℓ+1)i^ℓ for ℓ≥1.                  (1)

R1's complete derivation and finite physical feasibility are in `../R1/FINITE_CUTOFF_COST_ADDENDUM.md`, read in full. No uniform-in-L geometric neighborhood, nonlinear contraction, or right inverse for the complete scattering map is assumed here.

Use any real orthonormal spherical-harmonic basis. Put Hℓ(z)=hℓ^(1)(z)=jℓ(z)+iyℓ(z), with a capital H here reserved for a spherical Hankel function. A resonant degree n satisfies

    det [[jn(x),yn(x)],[jn(y),yn(y)]]=0.

For each such degree define the real nonzero number R_n=H_n(y)/H_n(x). Spherical Hankel functions never vanish for positive real argument by their Wronskian. The ratio is real precisely at shell Dirichlet resonance.

## 2. Actual first variations and the mixed derivative

Let κ=(κ_a,κ_b) be a real shape control in the kernel of the first shape difference L0=D_hΔ_I0(0). In each resonant degree its actual first shape fields coincide outside B_b; their common outgoing continuation is denoted vκ. Let v^h_j be the actual shape derivative for h at fixed I0 and U^J_j the actual total response to J. Set

    v^H_j=v^h_j+U^J_j.

This is the complete first variation for the simultaneous path h=εh^L, I=I0+εJ. It has incident part J and satisfies v^H_j|Γj=−h_jq_j. In all degrees ℓ≤L the two outgoing coefficients agree and

    e^(ix)v^H_ℓ(r)=Re(Cℓ)jℓ(kr)+Im(Cℓ)yℓ(kr),        (2)

a real radial function. Above L, the two actual fields generally differ and are kept as such.

The outgoing mixed derivative w_j representing

    D²_hΔ_I0(0)[h,κ]+D_hΔ_J(0)[κ]

has complete reference-wall data

    B_j=−h_j∂r vκ−κ_j∂r v^H_j−h_jκ_j∂r²U0.         (3)

Both walls appear, with their own actual fields. To derive (3), take the mixed ε,t derivative of the exact boundary condition

    U_j(ε,t)([r_j+εh_j(θ)+tκ_j(θ)]θ)=0,

with incident field I0+εJ. The two chain-rule cross terms and the second spatial derivative give exactly (3). There is no extra normal-variation term in these fixed radial graph coordinates. The mixed derivative is outgoing because the incidence has zero mixed derivative.

This is an actual derivative, not merely a formal boundary prescription. For completeness, its existence for fixed finite smooth h,κ follows directly by extending these graph velocities to a compact smooth collar diffeomorphism, equal to the identity near a fixed enclosing sphere. Pull the exterior problem back to a fixed annulus and impose the fixed outgoing DtN map on that outer sphere. The variational coefficient matrices are det(JΦ)JΦ^−1JΦ^−T and det(JΦ); in the finite parameters ε,t they are smooth (indeed analytic for sufficiently small parameters) as bounded coefficient multipliers. The reference variational operator is invertible by exterior uniqueness and the Fredholm construction. Its inverse near zero is given by the norm-convergent inverse perturbation series, so the pulled-back fields are twice differentiable in H¹. Smooth coefficients, walls and data give the needed higher Sobolev regularity by the usual local elliptic estimates, applied also to the differentiated equations. The chain rule above is then valid in trace spaces. The proof is the second parameter differentiation of the fixed-domain construction in Kirsch's Theorem2.1, whose complete Section2 proof was read locally; it uses no extra spectral assumption on the bounded shell.

## 3. Kernel coordinates, exact cokernel coordinates, and full E

Normalize a common kernel field by W=e^(ix)vκ. It is outgoing and its wall values are real because

    W(r_j,θ)=−Aκ_j(θ)/r_j.

Its imaginary part f=Im W is a real shell Dirichlet eigenfunction. Conversely every real radial Dirichlet function f_n=c1 j_n+c2 y_n is the imaginary part of the outgoing function (c2+ic1)H_n, which has real values on both walls. The controls κ_j=−r_j Re W(r_j)/A then realize it. Thus the real kernel controls are isomorphic to the complete real shell eigenspace, not to a chosen subspace with resonance removed.

For a fixed real resonant radial function f_m, the Wronskian gives

    f_m'(b)/f_m'(a)=a²/(b²R_m).                       (4)

Here primes mean physical r derivatives. Indeed W(r_j) is real and

    Im(W'(r_j))=W(r_j)/(k r_j²|H_m(kr_j)|²),

while W(b)=R_mW(a). Neither endpoint derivative is zero by radial ODE uniqueness.

For an outgoing difference with Hankel coefficient difference δt_m in a real angular mode of degree m, define its real cokernel coordinate by

    C_m(δt_m)=a²f_m'(a) Im[e^(ix)H_m(x)δt_m].         (5)

This functional annihilates every real first-order shape difference in that degree. If the two outgoing fields have Dirichlet wall coefficients B_a,B_b, (4) gives the equivalent complete-wall formula

    C_m= b²f_m'(b)Im(e^(ix)B_b)
          −a²f_m'(a)Im(e^(ix)B_a).                    (6)

One nonzero real functional is the entire cokernel in each resonant angular mode. In a nonresonant mode the two real shape controls map invertibly to the complex outgoing difference, so no cokernel occurs there. Section6 below proves that, for this precise seed, the **complete** resonance set is exactly {0,3}; hence its kernel and modal cokernel each have real dimension eight.

Here “modal cokernel” means the finite set of continuous residual functionals annihilating the range, not a claim that the full smoothing shape map has closed range or a bounded Fredholm inverse. Finite-harmonic real controls realize every finite-harmonic output satisfying these eight constraints, mode by mode. Those outputs are dense in the smooth-angular subspace satisfying the constraints, so its continuous range annihilator is exactly their eight-dimensional span. The actual unclosed range and its inversion costs remain separate.

## 4. Leading projected block and the exact radial cancellation

Choose a kernel coordinate with imaginary normalized field f_n(r)Y_n(θ). In (3), q_j and U0''/q_j are real after the common phase normalization; specifically U0''=−2q_j/r_j on its zero walls. The values W(r_j) and e^(ix)v^H_j(r_j) are real. In all relevant low modes the derivative of the latter field is also real by (2). Consequently

    Im(e^(ix)B_j)=−h_j f_n'(r_j)Y_n                 (7)

after projection against a resonant output of degree at most three. Combining (6) and (7), the leading block is **minus** the real symmetric matrix

    B_mn=∫S² [b²h_b f_m'(b)f_n'(b)
                      −a²h_a f_m'(a)f_n'(a)]Y_mY_n dθ. (8)

It is the actual two-wall normal-product splitting form, obtained here from the physical mixed boundary data. This identification imports no shell eigenvalue-perturbation theorem.

Why high modes have not been removed: every angular product contributing to an output degree m≤3 and a kernel degree n≤3 contains a third degree ℓ≤m+n≤6. The same bound applies to products involving the radial derivatives in (3). Thus for L≥6, the unmatched actual modes above L have exactly zero projection into (8). They persist in the full residual and other blocks. This is an exact spherical-harmonic product selection rule, not finite far-field equality.

Take f0(r)=sin(k(r−a))/r, so f0'(a)=k/a and f0'(b)=k/b. For the radial row against any resonant degree n, orthogonality selects only h_n. Resonance and (1) imply

    h_bn=(b/a)R_n h_an.                              (9)

Using (4), the corresponding radial coefficient in (8) is

    kb h_bn f_n'(b)−ka h_an f_n'(a)
      =kb[(b/a)R_n h_an][a²/(b²R_n)]f_n'(a)
         −ka h_an f_n'(a)=0.                         (10)

For n=0, (1) even gives h_a0=h_b0=0: its real radial combination is (1−A)sin(z−x)/z at each endpoint. Thus the entire radial row is zero. Symmetry of (8) makes the entire radial column zero as well. This is exact and comes from retaining the two real wall conditions and their derivative Wronskian; it is not a small numerical singular value.

In particular, the proposed order-ε inverse of the whole resonant block cannot exist. The radial cokernel has no order-ε sensitivity to any of the eight retained kernel controls. No discarded resonant mode or arbitrary complex load is responsible.

## 5. The remaining degree-three block

For degree three the common radial normal factors are the same for all seven angular modes. Define

    γ=a²/(b²R_3²)=x²/(y²R_3²),
    R_3=[(6y²−15)/(6x²−15)](x/y)^4.                  (11)

The last equality uses H3(z)=e^(iz)(z³+6iz²−15z−15i)/z⁴ and y−x=2π.

Only the even Legendre degrees 0,2,4,6 can enter a product of two degree-three harmonics. Degree zero vanishes. At the endpoints z=x,y, the exact dimensionless controls Eℓ(z)=Ak h_jℓ are

    E2(z)=−15/z,
    E4(z)=−90/z+945/z³,
    E6(z)=−273/z+16380/z³−135135/z⁵.                 (12)

These follow directly from the finite outgoing Hankel polynomial and αℓ=(2ℓ+1)i^ℓ in (1); the factors e^(iz−ix)=1 at both endpoints remove all trigonometric factors. Put Wℓ=γEℓ(y)−Eℓ(x). After division by the positive factor a²f3'(a)²/(Ak), the degree-three block (8) is multiplication by

    W2 P2(μ)+W4 P4(μ)+W6 P6(μ)

compressed to the seven-dimensional degree-three harmonic space, with μ=θ·d. Axial symmetry makes it diagonal in azimuthal order |m|. The exact normalized Gaunt coefficients are

| absolute m | P2 | P4 | P6 | multiplicity |
|---:|---:|---:|---:|---:|
| 0 | 4/15 | 2/11 | 100/429 | 1 |
| 1 | 1/5 | 1/33 | −25/143 | 2 |
| 2 | 0 | −7/33 | 10/143 | 2 |
| 3 | −1/3 | 1/11 | −5/429 | 2 |

They can be reproduced without a special-function package: divide

    ∫_(−1)^1 Pℓ(t)(1−t²)^m [d^mP3(t)/dt^m]²dt

by the same integral without Pℓ, using P3=(5t³−3t)/2 and exact polynomial arithmetic. This is exactly what the supplied script does.

## 6. Finite exact sign certificate and exhaustion of E

`resonant_schur_exact.py` uses Python's standard-library Fraction arithmetic and rigorous outward interval operations. All intermediate intervals are rounded outward to dyadic denominator 2^180. The source is short enough to inspect completely. The interval for π is obtained from Machin's identity π=16 arctan(1/5)−4 arctan(1/239), with alternating-series remainder bounds (38 and 12 terms). The identity follows from the tangent addition formula: tan(4 arctan(1/5))=120/119 and tan(4 arctan(1/5)−arctan(1/239))=1, with the angle in (0,π/2). Square roots use integer square-root enclosures. Decimal displays play no role in any asserted sign.

To check nonresonance, write

    Hℓ(z)=(-i)^(ℓ+1)e^(iz) Sℓ(z)/z,
    Sℓ(z)=Σ_(r=0)^ℓ [(ℓ+r)!/(r!(ℓ−r)!)] (i/(2z))^r.

Since y−x=2π, the sign of the Dirichlet determinant is the sign of

    Dℓ=Re Sℓ(x) Im Sℓ(y)−Im Sℓ(x) Re Sℓ(y).

The exact rational intervals establish

    −2<D1<−1,  −7<D2<−6,
    412<D4<413,  6727<D5<6728,  83336<D6<83337.        (13)

Degrees0 and3 are exactly resonant. Degree0 follows from y−x=2π. For degree3,

    Im[P(y)conjugate(P(x))]
       =−(y−x)[6(xy)²+45xy+225−15(y−x)²]=0

because xy=s and 2s²+15s+75−5T²=0. The script also certifies y²<56; the radial energy identity excludes every ℓ≥7 since ℓ(ℓ+1)≥56>y². Spherical-harmonic completeness now proves that the complete shell E has precisely dimension1+7=8. No unexamined low resonance remains.

For the four normalized eigenvalues β_|m| of (8)'s degree-three block, the same exact computation gives

    165903<β0<165904,
    −129365<β1<−129364,
    55547<β2<55548,
    −9135<β3<−9134.                                  (14)

All seven degree-three eigenvalues are nonzero. Thus B has rank exactly seven and kernel exactly the radial coordinate. Under cokernel convention (5), the physical projected mixed derivative is −B; its nonzero signs are therefore opposite those in (14). Its rank is unchanged.

The first execution hit Python's large-integer string serialization limit after exact Fraction denominators grew. This was a tooling/output failure, not a mathematical sign failure. The rejected script and genuine error log are retained. The repaired script uses outward dyadic rounding rather than changing runtime limits. The actual repaired run exited0, and `RESONANT_SCHUR_EXACT.json` contains all exact rational interval endpoints and the rank certificate.

## 7. Sources, actual derivative boundary, and evidence grade

The primary shape source is Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems9 (1993),81–96, DOI10.1088/0266-5611/9/1/005, paper_id `Kirsch1993DomainDerivative`, theorem_id `Theorem2.1` and following remarks, no arXiv id. Its complete relevant statement is: for a bounded connected C² sound-soft obstacle in R² or R³, fixed k>0 and incident plane wave, and a real C² boundary deformation field H, the far-field derivative exists and is the far field of the outgoing Helmholtz solution with boundary value −(H·ν)∂νU on the whole reference boundary; the exterior field difference quotients converge locally, and the following remark gives the Fréchet formulation. The complete Section2 proof was read at `../R4/downloads/Kirsch_1993.txt`, including the fixed-domain variational construction. Our base obstacles are smooth connected balls. Angular integration extends the result to the constant Herglotz seed; addition extends it to J. Section2 above explicitly supplies the additional mixed-derivative argument rather than attributing a second-derivative theorem to this source.

The native theorem lookup did not provide a carrying result; its genuine output is retained. The weighted eigenfunction normal-product formula is independently derived from actual two-wall mixed derivatives, so no spectral perturbation paper is imported as a black box. The finite rational computation supports only the finite leading block stated here. Neither first-order finite data matching nor this rank computation solves the full nonlinear inverse problem.

# theorem: exact deficiency of the proposed full resonant Newton block

## statement

At the exact concentric seed in section1, the complete real shell eigenspace and complete modal kernel/cokernel of the real shape difference have dimension eight, comprising degrees0 and3 only. For every fixed finite L≥6, along the actual real graphs h=εh^L of (1) and the common incident family Iε=I0+ε(p_d−I0), the fixed reference resonant cokernel projection of the actual control derivative, restricted to the reference kernel controls, has expansion

    C D_hΔ_(Iε)(εh^L)[κ]=−εBκ+o(ε),                 (15)

where kernel controls are identified with their complete imaginary normalized shell eigenfields. The leading matrix B is (8). It has rank exactly seven, its radial row and column are identically zero, and its degree-three block is invertible with the certified normalized eigenvalues (14).

The statement is about the actual projected derivative of the full physical far field. It does not set any unprojected residual to zero. It establishes a precise failed rank arrow: one cannot invert the full eight-dimensional resonant block at order ε after R1's particular finite correction. It does not show that the exact block at ε≠0 is singular, because a radial coefficient may appear at higher order.

## proof

Section2 establishes the genuine mixed derivative underlying (15). The derivative at ε=0 annihilates κ by its kernel definition. Sections3–4 compute its first ε coefficient as −B, retaining both physical wall fields. Harmonic product selection makes this coefficient independent of unmatched modes above L, without altering those modes. Equations(9)–(10) prove the radial row vanishes exactly, and symmetry gives the radial column. Sections5–6 compute the degree-three block and certify its seven nonzero eigenvalues; equation(13) and the high-degree energy bound exhaust all other possible shell resonances. These facts prove (15) and rank7. QED.

## first unproved arrow and original terminal consequence

The initially suggested next arrow was to compute a higher-order radial coefficient. The follow-through in `RADIAL_OPTICAL_COMPATIBILITY.md` repairs that interpretation: the radial cokernel is the optical normal of the actual residual manifold and is locally redundant when all other complete residual equations hold. Thus rank seven is not a static obstruction to iteration. The exact rank statement remains true, but a full eight-row inverse is unnecessary for the properly reduced physical residual. The pre-optical draft is preserved as `RESONANT_SCHUR_ADDENDUM_PRE_OPTICAL.md`.

The first remaining arrow is to solve the complete projected nonlinear residual with controlled real admissible wall graphs despite the infinite-mode cost. No uniform nonlinear remainder, full right inverse, convergence, admissible endpoint, original uniqueness theorem, or original unit-plane counterpair is established.

Terminal verdict: CHECKPOINT.


---
# Complete carrying module: tasks/R3/ACTUAL_FINITE7_CORRECTION_PROOF.md

# Actual nonlinear correction of the seven nonradial resonant residual coordinates

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. This file is a separate follow-through and does not alter any frozen earlier packet. It concerns an auxiliary radial-plus-plane incidence near the explicit spherical seed. The original fixed-plane inverse problem remains unresolved.

## 1. Fixed chart and precise objects

Use the exact seed, all normalizations and the real shape chart of `RESONANT_SCHUR_ADDENDUM.md`. Fix k>0 and d∈S², and put

    A=√(4π), L=2π, s=(−15+√(40L²−375))/4,
    x=(−L+√(L²+4s))/2, y=x+L, a=x/k, b=y/k,
    I0(r)=A j0(kr), p_d(z)=exp(ik d·z),
    Iε=I0+ε(p_d−I0),
    U0(r)=A exp(−ix)sin(kr−x)/(kr).

The reference obstacles are the complete balls B_a and B_b. Their scattered fields for I0 agree, with common total field U0 in r>b and its smooth radial extension into the shell. Let f=(f_a,f_b) be real radial graph displacements, and let

    X=C^(m,α)(S²;R)×C^(m,α)(S²;R),  m≥5, 0<α<1,
    Y=L²(S²;C), viewed as a real Banach space,
    Δ(f,ε)=F_b(f_b,ε)−F_a(f_a,ε).

Δ is the complete actual scattered far-field difference. On a fixed sufficiently small graph ball it has the exact affine-incidence form

    Δ(f,ε)=Δ0(f)+εΔ1(f),                              (1)

where Δ0,Δ1:X→Y are real analytic. This follows from the fully proved fixed-domain variational inversion in R1 `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section3, read in full. The coefficient inverse has an operator-norm convergent Neumann series on a fixed ball. Differentiating that series gives uniform bounds for derivatives through order three on a smaller fixed ball. Thus the derivative estimates below are uniform in all graph functions in that ball, not just along a fixed finite cutoff.

Let T:R⁷→X be the fixed injection of the seven real degree-three kernel controls, with coordinates identified with the imaginary phase-normalized shell eigenfields as in the Schur addendum. Every Tκ is real and consists only of degree-three harmonics on both walls. Let C3:Y→R⁷ be the fixed reference real degree-three cokernel functionals defined there. This bounded map extracts one real residual coordinate per degree-three angular mode; it does not extract the entire complex degree-three residual.

The complete full-E calculation gives

    D_fΔ(0,0)T=0,
    C3D_fΔ(0,0)=0,

and the explicitly certified matrix B3 in the Schur addendum is invertible. This is the seven-by-seven restriction of the full eight-dimensional resonant calculation, with the radial optical row handled separately by `RADIAL_OPTICAL_COMPATIBILITY.md`. No physical eigenfunction is projected out of an argument about the original full data.

For η=|ε|>0, let N=N(η) be the largest integer such that D_N=(2N−1)!!≤η^(−1/4). Let h^N be R1's actual real finite correction with all resonant parameters chosen zero, and set

    f_N=εh^N,   δ_N=||f_N||_X.

The exact R1 estimates are

    δ_N≤η^(3/4−o(1)),
    ||Δ(f_N,ε)||_Y≤η^(3/2−o(1)).                     (2)

Notation η^(p−o(1)) means that for every τ>0 there is a fixed Cτ and a smallness threshold with the corresponding quantity at most Cτ η^(p−τ). The cutoff may jump with ε; no differentiability of N(ε) is required.

## 2. The initial projected residual is uniformly O(η²)

The required sharper bound is

    |C3Δ(f_N,ε)|≤Rη²                                (3)

with a fixed constant R independent of N=N(η), for all sufficiently small η. The carrying proof is R1 `ACTUAL_RESONANT_RESIDUAL_PROOF.md`, read completely and bound to SHA256 f0e2566e6adb85ee3f827774a7fc62957a477d0d56c782921f8f09e6e8f81452. Its sign convention is exactly Δ=F_b−F_a and its functionals are exactly the ones used here.

Here is the mechanism and independent consistency check. The simultaneous second derivative at the spherical seed has actual wall value

    −2h_j^N ∂r v_j^H−(h_j^N)²U0''.

The normalized second term is real. For every retained degree ℓ≤N, the normalized combined first field e^(ix)v_j^H is real throughout the radial interval, so its normal derivative contributes no imaginary part. Only its actual unmatched plane-response modes ℓ'>N can contribute to C3. On a sphere these normal coefficients are

    −iα_(ℓ')k/[z_j²H_(ℓ')(z_j)],  z_j=kr_j.

The Wronskian gives this exact formula; no arbitrary normal load is substituted. Harmonic selection requires |ℓ'−ℓ|≤3, leaving only a bounded number of pairs with N−2≤ℓ≤N<ℓ'≤N+3. For the same wall, the product of the real control coefficient and the actual tail normal coefficient is bounded by a fixed multiple of

    (2ℓ+1)(2ℓ'+1) z_j^(ℓ'−ℓ−1) D_ℓ/D_(ℓ').

The Gaunt pairing with a normalized degree-three harmonic is at most

    4π||Y3||∞ /√[(2ℓ+1)(2ℓ'+1)].

Since ℓ'>ℓ,

    √[(2ℓ+1)(2ℓ'+1)] D_ℓ/D_(ℓ')
       ≤√[(2ℓ'+1)/(2ℓ+1)],

which is uniformly bounded for ℓ'−ℓ≤3. The fixed wall-power factor is also uniformly bounded. This yields a uniform bound on the projected quadratic derivative. Affine incidence and the fixed analytic chart give remainder C(δ_N³+ηδ_N²), which is o(η²) by (2). The projected first-order residual is exactly zero because N≥6. Together these give (3), without changing any mode of the physical incident field or deleting its unmatched tail.

## 3. A uniform inverse for the actual moving-cutoff seven block

Define the ACTUAL finite-dimensional nonlinear map

    Φε(κ)=C3Δ(f_N+Tκ,ε),  κ∈R⁷,
    Hε=DκΦε(0)=C3D_fΔ(f_N,ε)T.

The analytic derivative Taylor formula from (1) gives

    Hε=C3D_f²Δ0(0)[f_N,T·]
             +ε C3D_fΔ1(0)T+Eε,
    ||Eε||≤C(δ_N²+ηδ_N).                            (4)

There is no independent η² remainder: the incidence dependence is exactly affine, and Δ1 is differentiated only to first order in f here. Also C3D_fΔ0(0)T=0 by the kernel condition.

The exact harmonic selection calculation in the Schur addendum makes the displayed linear coefficient **exactly** −εB3 for every N≥6. Hence

    Hε=−εB3+Eε,
    ||Eε||/η≤C(δ_N²/η+δ_N)→0.                       (5)

This is uniform for the moving cutoff, not an application of a fixed-N little-o estimate. Put β=||B3^−1|| in the chosen fixed finite-dimensional norms. For small enough η,

    ||Hε^−1||≤2β/η.                                 (6)

No inverse of the infinite-dimensional nonresonant shape map is asserted.

## 4. The crucial actual parity cancellation

For any κ,λ∈R⁷,

    C3D_f²Δ(0,0)[Tκ,Tλ]=0.                           (7)

To prove this, use the actual spherical shape-derivative fields. The seed total field and its normal derivatives are radial. The first pure-shape fields for Tκ,Tλ have only degree three and are odd under θ↦−θ. The mixed wall value on each reference sphere is

    −(Tκ)_j∂r vλ_j−(Tλ)_j∂r vκ_j
                  −(Tκ)_j(Tλ)_j U0''.

Each product is even. The actual outgoing exterior solution for an even boundary value on a sphere is even, by reflection and exterior uniqueness. Thus its far field has no degree-three component, proving(7). This argument retains both walls and the exact physical shape derivatives; it is not a generic vanishing-Hessian assumption.

Uniform analyticity, (7), and affine incidence now imply, for |κ|≤r,

    ||Dκ²Φε(κ)||≤C(δ_N+η+r).                         (8)

The fixed norm of T is absorbed in C. The estimate comes from the uniformly bounded third f derivative of Δ0 and second f derivative of Δ1 on the fixed chart.

Without (7), a bound merely of order one on the Hessian would produce a contraction factor of order r/η. At the necessary radius r=O(η), that factor need not be small. Thus the actual parity cancellation is a necessary ingredient of the present proof.

## 5. An actual finite-dimensional contraction

Let R be the fixed residual constant in (3). Choose a fixed M>4βR and set r=Mη. On the real closed ball |κ|≤r define

    Tε(κ)=κ−Hε^−1 Φε(κ).

This map uses the actual physical response Δ, not a quadratic surrogate. Equations(3),(6) give

    |Tε(0)|≤2βRη<r/2.

By(8),

    ||DTε(κ)||
      ≤(2β/η) C(δ_N+η+r)|κ|
      ≤2βCM[δ_N+(M+1)η]→0.                          (9)

For all sufficiently small η the last expression is at most1/2. Then

    |Tε(κ)|≤r/2+(1/2)|κ|≤r,

so Tε is a contraction of the closed real ball into itself. The Banach fixed-point argument can be proved directly by starting at κ0=0: successive differences decrease geometrically, hence the iterates are Cauchy in R⁷, their limit lies in the closed ball, continuity makes it a fixed point, and the same strict Lipschitz bound makes that fixed point unique in the ball. Denote it κε. It satisfies

    |κε|≤Mη,
    C3Δ(f_N+Tκε,ε)=0.                                (10)

Thus a genuine nonlinear seven-coordinate correction exists, with size O(|ε|), for every sufficiently small nonzero real ε. This is a mathematical existence/convergence proof using the actual scattering map; no PDE solver has been run and no numerical value of κε is claimed.

With the Euclidean norm in an orthonormal real degree-three basis, the unique solution is in fact zonal about d. Indeed f_N and Iε are invariant under rotations fixing d; T and C3 intertwine that rotation action, and the actual scattering solutions are equivariant by uniqueness. Thus rotating κε gives another solution of the same seven equations in the same invariant ball. Uniqueness forces that solution to equal κε for every such rotation, so its six nonzonal coordinates vanish. This symmetry fact is not used to discard any equation in the contraction proof.

## 6. Admissibility and the remaining complete residual

Set f̃ε=f_N+Tκε. These are real finite-harmonic graph functions. Since ||Tκε||_X≤Cη,

    ||f̃ε||_X≤η^(3/4−o(1)).                           (11)

For small η the two radii stay positive and their gap stays positive. Each graph is a complete C-infinity embedded sphere, with a bounded interior and connected exterior. The obstacles remain distinct. No limiting nonsmooth obstacle is used.

The full physical far-field change caused by Tκε obeys

    ||Δ(f_N+Tκε,ε)−Δ(f_N,ε)||_Y
       ≤C(δ_N+η+|κε|)|κε|.                          (12)

Indeed integrate D_fΔ along the segment and subtract D_fΔ(0,0)Tκε=0; the uniform analytic derivative bound gives(12). Equations(2),(10) therefore imply

    ||Δ(f̃ε,ε)||_Y≤η^(3/2−o(1)).                     (13)

All unprojected angular data remain in this bound. Only the seven real reference cokernel coordinates in(10) have been solved exactly. This does not make the complete complex degree-three component zero, nor the full far field zero.

Moreover the resulting full residual is nonzero for all sufficiently small η, using R1's checked local static rate barrier: for every γ>2/3 and C0<∞, exact equality is impossible for real admissible graph pairs of size at most C0η^γ near this seed. Choose τ<1/12 in(11), so γ=3/4−τ>2/3. The corrected graphs obey that bound, and hence cannot be an exact full same-data pair. This invocation uses the complete proof of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, which was read; it does not use a verifier verdict as a premise.

The optical identity still holds for these actual fields. The radial residual equation is locally redundant **if all the remaining complete projected equations are solved**. Equation(10) solves only seven of those equations, so it cannot be combined with optical redundancy to declare full equality.

## 7. Scope and first remaining physical arrow

This closes a specific new finite correction step: the moving-cutoff actual seven block is uniformly invertible at scaleη, its parity-controlled nonlinear map contracts on a radiusO(η), and a real admissible graph correction kills its seven actual reference cokernel coordinates exactly. No all-mode inverse, full residual root, repeated contraction with uniform constants, smooth endpoint continuation, or original coefficient-one-plane counterpair follows.

The first remaining arrow is to control the remaining complete projected residual in the actual nonspherical geometry, with real wall corrections and geometry bounds that can escape the already excluded local size rate. The incidence here is Iε near the auxiliary radial seed, not p_d at ε=1.

## 8. Dependencies and evidence

Carrying inputs, all read in full, are:

- R1 `NONLINEAR_RATE_BARRIER_PROOF_V2.md`: fixed-chart analytic inversion and the local static rate barrier; SHA256 39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff.
- R1 `ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md`: the actual finite correction and its full residual and graph-norm bounds; SHA256 5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3.
- R1 `ACTUAL_RESONANT_RESIDUAL_PROOF.md`: the uniform O(η²) actual projected residual; SHA256 f0e2566e6adb85ee3f827774a7fc62957a477d0d56c782921f8f09e6e8f81452.
- R3 `RESONANT_SCHUR_ADDENDUM.md`: the exact physical mixed block and full-E calculation; SHA256 409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a. Its exact interval certificate `RESONANT_SCHUR_EXACT.json` has SHA256 e1f5ef22e6ea4bcbd0280ed9134080e0f00a0444d9fa7e11618b32c0a8362b48.

The primary source for the actual first shape derivative is Kirsch1993DomainDerivative, Theorem2.1 and following remarks, DOI10.1088/0266-5611/9/1/005: for a bounded connected C² sound-soft obstacle in dimension two or three, a real C² boundary deformation at fixed positive k has a far-field derivative equal to the outgoing Helmholtz solution with boundary value minus the normal displacement times the actual total normal derivative; the physical differentiated fields converge on compact exterior subsets. The complete proof was read, and the balls and their smooth finite graphs satisfy the stated boundary and connectivity assumptions. The stronger analytic derivative estimates are derived directly from the fixed-domain inverse, not attributed to this first-derivative theorem. No theorem from a retrieved arXiv paper is imported.

Native theorem search was performed for this follow-through; its unrelated results supplied no imported theorem. No new model, descendant, independent verifier, solver, installation, service, Git or Goal action was performed.

For reproducibility, use the literal seed and cutoff in section1; reconstruct h^N from R1's formula(1.1); use the C3 and T normalizations in the fixed Schur addendum; replay `resonant_schur_exact.py` with the installed Python to check its rational matrix certificate; and follow estimates(3)–(9) with fixed constants on one fixed analytic chart. The proof is not based on the value of any computed κ or on numerical scattering. `FINITE7_CHECKSUMS.sha256` binds this new packet without changing the earlier manifests.

## 9. Main scoped theorem

### statement

For the exact fixed seed, k,d, actual incident family Iε and actual outgoing sound-soft scattering map Δ defined in section1, fix m≥5 and 0<α<1. Let h^N be the real finite graph correction in R1's source with all resonant parameters zero, choose N largest with (2N−1)!!≤|ε|^(−1/4), and let T and C3 be the fixed real seven-dimensional kernel and cokernel maps above. There are constants M,ε0>0 such that for every real ε with 0<|ε|<ε0 there is a unique κε in the closed Euclidean ball |κ|≤M|ε| satisfying

    C3Δ(εh^N+Tκε,ε)=0.

The graph pair f̃ε=εh^N+Tκε consists of actual smooth real distinct sound-soft obstacles with connected exteriors; it is zonal about d and satisfies

    ||f̃ε||_X≤|ε|^(3/4−o(1)),
    0<||Δ(f̃ε,ε)||_(L²(S²))≤|ε|^(3/2−o(1)).

The seven equations are exact real reference cokernel coordinates of the full actual residual. They are not equality of the full far fields or the full complex degree-three component. The incidence is Iε near ε=0, not the original coefficient-one plane at ε=1.

### proof

The fully physical source in section2 proves the uniform initial bound(3). Section3 proves actual invertibility(6) at the moving cutoff; section4 proves the exact parity identity(7) and the uniform actual Hessian estimate(8). The contraction of section5 proves existence, uniqueness in the stated ball, the O(|ε|) bound and the seven exact equations, and its equivariance argument proves zonality. Section6 gives real smooth admissibility and the complete residual upper bound. Its invocation of the fully stated local rate barrier gives strict positivity of that complete residual. All constants are fixed before choosing ε, and no N-dependent Taylor remainder is used. This proves the scoped statement.

Original status: UNRESOLVED. Terminal verdict: CHECKPOINT.


---
# Complete carrying module: tasks/R6/NODAL_FULL_TAIL_RETURN_PROOF.md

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


---
# Complete carrying module: tasks/R4/NODAL_MOVING_CUTOFF_RETURN_PROOF.md

# Full shell splitting and physical exclusion for the specified nodal repair family

AUTHOR_RESEARCH, C088 R4, RH_MODE=RETHLAS_ONLY. This is a separate complete candidate for a bounded physical-return test. It does not alter the earlier frozen all-N/static proofs. The family below consists of actual whole nodal walls for an explicitly stated auxiliary finite incident field. The conclusion concerns their actual COMPLETE mixed-plane response. Neither the auxiliary pair nor this exclusion solves original arbitrary-obstacle uniqueness.

## 1. Definitions and exact complete reference eigenspace

Fix the original k>0 and d in S². Write c=sqrt(4pi), L=2pi,

    s=(-15+sqrt(40L²-375))/4,
    x=(-L+sqrt(L²+4s))/2, y=x+L,
    a=x/k, b=y/k,
    I0=c j0(kr), U0=c e^(-ix) sin(kr-x)/(kr).

The actual seed obstacles are the balls B_a,B_b. Their common scattered field is -c e^(-ix)sin(x)e^(ikr)/(kr), outgoing, nonzero and singular only at0 inside both materials. Let Omega0={a<r<b}. Put mu=theta·d and let P_l be the usual Legendre polynomial, P_l(1)=1. Define

    p_N(r,theta)=sum_(l=0)^N (2l+1)i^l j_l(kr)P_l(mu),
    alpha_l=(2l+1)i^l-c 1_(l=0), C_l=e^(ix)alpha_l,
    V_N=e^(-ix) sum_(l=0)^N [Re(C_l)j_l(kr)+Im(C_l)y_l(kr)]P_l(mu),
    I_(epsilon,N)=(1-epsilon)I0+epsilon p_N,
    I_epsilon=(1-epsilon)I0+epsilon exp(ikX·d).

Here epsilon is real, eta=|epsilon|, and N>=6. In particular alpha_0=1-c, not0. The seed amplitude agrees exactly with the accepted C088 seed and the R3 controls.

The complete reference real Dirichlet eigenspace at k² consists EXACTLY of degree0 and all seven degree3 modes. A precise carrying source is R3/RESONANT_SCHUR_ADDENDUM.md Sections3–6, read in full together with its complete exact script. Its proof does not assume this exhaustion: degrees0 and3 are exactly resonant; a rational interval computation bounds the other low-degree determinants by

    -2<D1<-1, -7<D2<-6, 412<D4<413,
    6727<D5<6728, 83336<D6<83337.

The exact bound y²<56 and radial energy identity exclude all l>=7. The determinant for degree3 vanishes because xy=s, y-x=2pi and 2s²+15s+75-5L²=0. Spherical-harmonic completeness then gives dimension8. The script uses standard-library Fraction arithmetic with outward dyadic rounding and rigorous Machin-series pi bounds. R4 read it completely and replayed a copy in its own directory; actual output is retained. This computation proves only the finite signs and bounds it explicitly tests, with the accompanying radial completeness argument carrying exhaustion.

Choose a real basis psi_0,...,psi_7 of this COMPLETE space with real orthonormal angular factors, psi_0=f0(r)Y00, f0=sin(k(r-a))/r, and psi_1,...,psi_7=f3(r)Y3m. Put G_ij=integral_Omega0 psi_i psi_j. G is positive diagonal, with one radial entry and a common positive degree3 entry.

Define the real wall velocities

    h_j^N(theta)=-r_j/c sum_(l<=N)
          [Re(C_l)j_l(kr_j)+Im(C_l)y_l(kr_j)]P_l(mu),
    r_a=a, r_b=b.

For every N>=6 the matrix

    B_mn=integral_S² [b² h_b^N f_m'(b)f_n'(b)
                     -a² h_a^N f_m'(a)f_n'(a)]Y_mY_n
                                                        (1.1)

is the same fixed symmetric matrix, because every product of two reference angular modes has degree at most6. R3 proves its radial row and column vanish exactly by the complete-wall derivative Wronskian. Its degree3 block is invertible. After division by its common positive radial/normalization factor, its four eigenvalues, with multiplicities1,2,2,2, lie respectively in

    (165903,165904), (-129365,-129364),
    (55547,55548), (-9135,-9134).

Consequently H_*=-G^(-1/2) B G^(-1/2) has precisely one zero eigenvalue and seven fixed nonzero real eigenvalues mu_1,...,mu_7. Let mu_*=min_i|mu_i|>0. Normalizing by G is essential: the displayed numerical intervals are not themselves eigenvalue slopes in an arbitrarily normalized radial basis.

## 2. Uniform finite-field and whole-wall nodal estimates

Fix m>=5 and 0<beta<1. Choose a fixed compact radial annulus K containing [a,b] in its interior and bounded away from0. There exist constants C,K0>1, depending only on the seed, this annulus,m,beta, such that

    ||V_N||_(C^(m+2,beta)(K×S²)) <= C K0^N D_N,
    D_N=(2N-1)!!.                                  (2.1)

One direct proof uses the exact finite spherical Hankel formula

    h_l^(1)(z)=(-i)^(l+1)e^(iz)/z
       sum_(q=0)^l [(l+q)!/(q!(l-q)!2^q)](i/z)^q.

For 0<=q<=l its positive coefficient is at most the last coefficient (2l-1)!!: consecutive coefficients are nondecreasing, since their ratio is (l+q+1)(l-q)/(2(q+1))>=1. On the fixed positive z interval, each fixed number of radial derivatives introduces only a polynomial factor in l and an exponential factor depending on the fixed lower endpoint. Legendre angular derivatives of any fixed order have polynomial bounds in l, obtained from the polynomial derivative bounds on[-1,1] and smooth spherical coordinate charts; one additional derivative controls the stated Hölder norm. Since |C_l|<=2l+1+c, summing l<=N and absorbing every fixed polynomial factor into K0^N proves(2.1). j_l and y_l are the real and imaginary parts of h_l, so the same estimate applies to their real combination. No asymptotic replacement is involved.

Set w0=e^(ix)U0 and w_N=e^(ix)V_N, both REAL on K. At the two reference radii,

    w0(r_j)=0, q_j^real=w0'(r_j)=c/r_j>0.

There are constants rho0,C1 independent of N such that, whenever

    rho_(epsilon,N):=eta K1^N D_N < rho0             (2.2)

for one enlarged fixed K1>1, each equation

    w0(r_j+f_j(theta))+epsilon w_N(r_j+f_j(theta),theta)=0

has a unique small whole real graph branch f_j=f_(j,epsilon,N), and

    ||f_a||_(C^(m,beta))+||f_b||_(C^(m,beta)) <= C1 rho_(epsilon,N),
    ||f-epsilon h^N||_(C^(m,beta)×C^(m,beta)) <= C1 rho_(epsilon,N)².
                                                        (2.3)

Here and below product norms are sums. To verify uniformity, write z=epsilon w_N. Taylor expansion at r_j gives, exactly,

    q_j^real f_j+z(r_j,theta)
       =-[w0(r_j+f_j)-q_j^real f_j]
        -[z(r_j+f_j,theta)-z(r_j,theta)].           (2.4)

The first bracket has C^(m,beta) norm at most C||f_j||². The second equals

    f_j integral_0^1 partial_r z(r_j+t f_j,theta)dt

and has norm at most C||z||_(C^(m+1,beta))||f_j||_(C^(m,beta)) on a fixed small graph ball. Product and composition constants depend only on that ball and the fixed chart. The corresponding fixed-point equation is a contraction on a ball of radius C||z||_(C^(m+1,beta)) when this norm is sufficiently small. Equivalently, apply the quantitative implicit function theorem with the fixed nonzero multiplier q_j^real; the stronger norm in(2.1) supplies any needed composition derivatives. This proves the first bound in(2.3). Substitute it into(2.4) and use h_j^N=-w_N(r_j)/q_j^real to obtain the second. Each field w_N is a finite analytic sum away from0, so the small entire graph branch is smooth by the pointwise implicit function theorem and compactness.

For small rho these two complete walls have positive radii and a positive radial gap. The corresponding star-shaped obstacles D_a(f),D_b(f) are distinct, nested, smooth, and have connected exteriors. The intervening shell Omega_f is connected. The common nodal total field is

    U_(epsilon,N)=U0+epsilon V_N.

Its incident/outgoing split is exact. In each degree the scattered coefficient in V_N is

    t_l=-i e^(-ix) Im(C_l),
    V_N=(p_N-I0)+sum_(l<=N)t_l h_l^(1)(kr)P_l(mu).

Thus U_(epsilon,N)-I_(epsilon,N) is outgoing and has poles only at0, strictly inside both materials. Since it vanishes on both entire actual walls, exterior uniqueness identifies it as the actual total response to I_(epsilon,N) for BOTH obstacles. No free boundary source was chosen. The real field e^(ix)U_(epsilon,N) is nonzero on Omega_f: by(2.1) it is uniformly close to the nonzero w0 on some fixed interior compact patch. It is therefore an actual Dirichlet eigenfunction of Omega_f at the EXACT eigenvalue k².

## 3. A uniform full Riesz reduction in one fixed graph chart

We now prove the perturbation statement needed for moving N. A separate one-parameter expansion with constants depending on N would be insufficient.

For every small real f=(f_a,f_b), choose the shell diffeomorphism T_f=Id+X_f, where X_f is a fixed continuous linear radial extension of the two wall displacements, using disjoint fixed collars. It maps Omega0 onto Omega_f. Work in the FIXED real Hilbert space H=H0^1(Omega0), with inner product a0(u,v)=integral grad u·grad v. Poincaré makes this a Hilbert norm. Set

    a_f(u,v)=integral J_f DT_f^(-1)DT_f^(-T) grad u·grad v,
    b_f(u,v)=integral J_f u v,
    J_f=det DT_f.

Let A_f and B_f be their bounded representing operators relative to a0. A_0=Id, A_f is uniformly positive, B_f is positive compact, and both maps are real analytic in the C^1 graph norm near0. This follows directly from the convergent matrix inverse series and determinant polynomial for DT_f, bounded coefficient multiplication, and compact H0^1→L2 inclusion. On a fixed smaller graph ball their first and second derivatives are uniformly bounded. The same is true for

    C_f=A_f^(-1/2) B_f A_f^(-1/2),                 (3.1)

by the norm-convergent binomial series for A_f^(-1/2) about Id. C_f is compact selfadjoint on the FIXED H. Its nonzero eigenvalues are exactly 1/lambda_j(Omega_f), with multiplicity, because the equation C_f v=t v is equivalent under u=A_f^(-1/2)v to a_f(u,.)=t^(-1)b_f(u,.).

Let t0=1/k². The complete t0 eigenspace has dimension8 by Section1. Choose a fixed small circle Gamma centered at t0 enclosing no other point of the compact selfadjoint spectrum of C0 and not enclosing0. If f is small in C^1, the resolvent on Gamma is uniformly bounded by its reference bound and a Neumann series. Therefore

    P_f=(2pi i)^(-1) integral_Gamma (z-C_f)^(-1)dz

is analytic in operator norm with uniformly bounded second derivative. For real f it is the orthogonal spectral projection of C_f onto the ENTIRE cluster. Its rank is8, since ||P_f-P_0||<1 makes their ranges isomorphic. This keeps all shell modes and prevents any outside eigenvalue from being mistaken for an unexamined k² mode.

Choose an isometry E:R^8→H onto range(P0), using the basis phi_i/k, where phi_i=sum_j psi_j(G^(-1/2))_ji is L2-orthonormal. Define

    Q_f=P_f E (E*P_f E)^(-1/2),
    M_f=Q_f* C_f Q_f, L_f=M_f^(-1).                (3.2)

The inverse square root is defined by its finite matrix power series near Id. Q_f is an isometry onto the full range(P_f), since P_f is orthogonal. M_f is symmetric and positive, and its eight eigenvalues are the complete reciprocal cluster. L_f is a real symmetric8×8 analytic matrix whose eigenvalues are EXACTLY all eight Dirichlet eigenvalues of Omega_f in this reference cluster. L0=k²Id. All maps in(3.2) have uniform second derivative on one fixed small graph ball. Hence

    ||L_f-k²Id-DL_0[f]|| <= C ||f||_(C^1×C^1)²,  (3.3)

with C independent of f, N and epsilon.

The derivative has the standard complete Hadamard form, which can be derived here without importing a multiple-eigenvalue differentiability theorem:

    (DL_0[h])_ij=a'_0[h](phi_i,phi_j)-k²b'_0[h](phi_i,phi_j)
       =-integral_partialOmega0 (X_h·nu) partial_nu phi_i partial_nu phi_j.
                                                        (3.4)

For the first equality, C'_0=B'_0-(A'_0 B0+B0 A'_0)/2. Restricted to E, B0=t0Id. The derivatives of Q_f in Q_f*C_fQ_f cancel because C0=t0Id there and Q_f*Q_f=Id. Differentiating the inverse M_f^(-1) then gives the first equality with the factor k normalization in E as specified above.

For the second equality expand J'=div X_h and (DT^-1DT^-T)'=-DX_h-DX_h^T. The volume integrand is the divergence of

    X_h(grad phi_i·grad phi_j-k²phi_i phi_j)
      -(X_h·grad phi_i)grad phi_j-(X_h·grad phi_j)grad phi_i.

The eigenfunction equations cancel the remaining interior terms. On the complete Dirichlet boundary the tangential derivatives vanish, and the normal component of this vector is -(X_h·nu)partial_nu phi_i partial_nu phi_j. This proves(3.4). At the inner sphere nu=-e_r and X_h·nu=-h_a; at the outer sphere nu=e_r and X_h·nu=h_b. Therefore

    DL_0[h^N]=-G^(-1/2) B G^(-1/2)=H_*           (3.5)

for every N>=6, with the sign and both wall contributions retained.

## 4. Uniform spectral separation on the actual nodal walls

Apply(3.3) to the actual f_(epsilon,N) from Section2. By the bounded linearity of DL0, (2.3) and(3.5),

    L_(f_(epsilon,N))=k²Id+epsilon H_*+R_(epsilon,N),
    ||R_(epsilon,N)|| <= C eta² K2^(2N) D_N²       (4.1)

for an enlarged fixed K2>1. This is a uniform two-parameter estimate. The intrinsic spectral Taylor remainder is O(||f||²); the additional nodal-graph correction is bounded by the displayed budget. We do NOT replace that budget by O(delta_actual²) without an independent lower comparison for the actual graph norm.

Suppose a sequence of nonzero real epsilon tending to0 and integers N>=6 satisfies

    eta K2^(2N) D_N² ->0.                         (4.2)

Then eta K2^N D_N→0, so the actual nodal graphs and the fixed cluster construction both exist eventually. Weyl's finite symmetric-matrix eigenvalue inequality, following immediately from min-max, bounds each ordered eigenvalue perturbation in(4.1) by ||R||. The seven nonzero eigenvalues of epsilon H_* have absolute value at least eta mu_*. Consequently seven of the eight cluster eigenvalues lie a distance at least eta mu_*/2 from k² for all sufficiently small eta. This conclusion holds for either sign of epsilon; only ordering reverses.

Section2 supplies a nonzero actual nodal eigenfunction at EXACT k². Thus the remaining cluster eigenvalue is k², and it is simple. Because P_f accounts for the entire isolated cluster and no other eigenvalue can enter its fixed spectral window, the COMPLETE real Dirichlet eigenspace of Omega_f at k² has dimension exactly1. No modes outside degrees0,3 were discarded after the geometry moved: the full Riesz projection, rather than an angular truncation of the moving shell, supplies this assertion.

For the cutoff regime requested in the task, let fixed 0<aExp<1/2 and choose N=N(eta)>=6 with

    D_N=eta^(-aExp+o(1)).                         (4.3)

This convention allows the unavoidable jumps of the factorial sequence; the stronger interpretation D_N asymptotic to a constant times eta^(-aExp) also suffices. For example take the largest integer N with D_N<=eta^(-aExp). The ratio D_(N+1)/D_N=2N+1 gives(4.3). Since log D_N is of order N log(N+1), (4.3) implies N=o(log(1/eta)), and hence every fixed K2^(2N)=eta^(-o(1)). Therefore

    eta K2^(2N) D_N²=eta^(1-2aExp-o(1))->0,

which proves(4.2). At aExp=1/2 this argument gives no decay; it does not exclude the critical cutoff used in the sharper nodal residual upper bound. That limit is outside the theorem.

## 5. Complete physical return from simple E

Consider these SAME actual nodal obstacles, now illuminated by the COMPLETE I_epsilon=(1-epsilon)I0+epsilon p_d. Suppose their entire complex far fields agreed. By Rellich and exterior uniqueness their actual total fields would agree on the outer exterior. The field U from the inner obstacle is defined throughout Omega_f, has zero trace at the inner wall, and by its smooth continuation to the outer wall and the actual outer-obstacle zero trace also vanishes there. Both Re U and Im U therefore belong to the COMPLETE real eigenspace at k².

When that space is one-dimensional, U=z psi on Omega_f for a real eigenfunction psi and one complex constant z. U is not identically zero: otherwise unique continuation would make the whole exterior total zero, whereas its nonzero plane coefficient epsilon cannot be canceled by the radial I0 plus an outgoing field at infinity. Hence z!=0. Let z=|z|e^(i theta0). The real Helmholtz solution Im(e^(-i theta0)U) vanishes on the open shell and thus throughout the connected actual inner exterior by unique continuation. But there

    Im(e^(-i theta0)U(X))
      =Im(e^(-i theta0)epsilon exp(ikX·d))+O(1/|X|).

The auxiliary radial I0 and the physical outgoing scattered field both contribute only O(1/|X|). Along X=r d the first term reaches the fixed positive amplitude eta along an unbounded sequence. It cannot vanish identically. This is a contradiction involving the actual complete incident field and all actual outgoing modes. Neither p_N nor the auxiliary same-data fact has been substituted for the complete return illumination.

## 6. Sources, evidence and limits

The new uniform estimate is proved directly in Sections2–4. Native directed theorem search was performed and its raw result retained. As a primary comparison, Takashi Suzuki and Takuya Tsuchiya, *Hadamard variation of eigenvalues with respect to general domain perturbations*, paper_id `SuzukiTsuchiya2309.00273v2`, arXiv `2309.00273v2`, theorem_id `Theorem1 / abstract Theorems10 and12`, was downloaded and read. Complete comparison statement: for real Hilbert spaces V compactly embedded in X, uniformly bounded coercive symmetric energy forms A_t on V and mass forms B_t on X, operator-norm differentiability at t, and an isolated eigenvalue of multiplicity q of A_t u=lambda B_t u, the q one-sided ordered eigenvalue derivatives are the ordered eigenvalues of A'_t-lambda B'_t restricted to that full eigenspace with B_t-orthonormal basis; ordering reverses for the left derivative. The paper's domain formulation uses bi-Lipschitz deformations with uniformly differentiable Jacobian and inverse Jacobian. Its definitions, complete first-derivative statement and proof via Lemma11/Theorem12 were read from the extracted primary text. Our bounded smooth shell, complete Dirichlet condition and pullback forms meet these hypotheses. This comparison does NOT by itself give the required moving-N uniform quadratic estimate: Sections2–4 prove that additional estimate through one fixed Banach chart and full compact-operator projection.

The R3 finite rank/exhaustion computation is a separate newly read carrying dependency, not part of the earlier accepted A–E proof. The exact script was replayed in R4 with actual successful output. The present full proof has not been submitted to a verifier by this worker. Reviewer or author agreement is not verifier acceptance.

The conclusion is a route exclusion only for the explicitly specified nodal repair family. Its critical-cutoff aExp=1/2 return remains undecided by this estimate. It does not assert a lower bound for the nonzero residual, apply to arbitrary perturbations of equal norm, prove a uniform inverse, or settle original unit-plane uniqueness. For aExp<1/3 the earlier gamma>2/3 graph-rate exclusion already implies nonmatching; the range1/3<=aExp<1/2 is the substantive extra specified-family test here. No conclusion at the endpoint aExp=1/2 is obtained by continuity.

# theorem: subcritical moving-cutoff nodal repairs cannot exactly return to the complete plane mixture

## statement

Use the exact seed, finite fields and real whole nodal graph branches defined in Sections1–2, with the original fixed k>0,d and c=sqrt(4pi). Fix m>=5 and0<beta<1. There is a fixed K2>1 such that, for every sequence epsilon_n∈R\{0} tending to0 and integers N_n>=6 satisfying |epsilon_n| K2^(2N_n) ((2N_n-1)!!)^2→0, the complete real shell eigenspace at k² for these ACTUAL nodal graph obstacles has dimension exactly1 for all sufficiently large n. Their exact full complex far fields for the SAME COMPLETE illumination (1-epsilon_n)I0+epsilon_n exp(ikX·d) are therefore unequal.

In particular this holds for every fixed0<aExp<1/2 and every moving cutoff satisfying (2N_n-1)!!=|epsilon_n|^(-aExp+o(1)). Each pair remains an exact same-data pair for its explicitly auxiliary finite illumination (1-epsilon_n)I0+epsilon_n p_(N_n), with its full actual incident/outgoing decomposition retained. The statement excludes a specified physical return mechanism; it makes no original all-obstacle uniqueness assertion and no assertion at aExp=1/2.

## proof

Section1 retains the complete reference eigenspace and proves the fixed rank7 leading form through its exact recorded dependency. Section2 constructs the actual whole nodal walls, supplies their uniform quadratic displacement expansion and exact physical auxiliary response. Section3 constructs a full rank8 Riesz reduction in one fixed graph chart and proves the uniform quadratic spectral estimate with the exact two-wall Hadamard derivative. Section4 applies these estimates at the moving cutoff: seven cluster eigenvalues separate from k² by a fixed positive multiple of |epsilon_n|, while the actual nodal field keeps one eigenvalue exactly k². The complete eigenspace is consequently one-dimensional. Section5 applies the full physical return argument and contradicts the nondecaying plane component. The factorial estimate in Section4 proves the stated subcritical cutoff consequence. This proves the selected theorem.

First open original arrow: an incidence-specific static exclusion or exact admissible realization for an arbitrary unchanged original-plane pair, without the specified auxiliary seed and nodal construction.

Reproduction: inspect and replay `replay_nodal_rank_exact.py`; verify the nodal estimates(2.1)–(2.4); check the full projection and inverse constructions(3.1)–(3.4); compare the graph error budget to |epsilon|; then apply the actual complete-field argument in Section5. All old frozen proof files remain untouched.

Terminal verdict: CHECKPOINT.


---
# Complete carrying module: tasks/R3/critical_cutoff/CRITICAL_AXISYMMETRIC_NODAL_PROOF.md

# Actual axisymmetric spectral return at the critical nodal cutoff

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. This new packet concerns the specified actual nodal-wall family and its complete restored incidence. It preserves all earlier proofs. No independent verification is claimed here. The original arbitrary-obstacle coefficient-one-plane problem remains unresolved.

## 1. Exact objects and scope

Fix k>0 and d∈S². Put

    c=√(4π), L=2π, s=(−15+√(40L²−375))/4,
    x=(−L+√(L²+4s))/2, y=x+L, a=x/k, b=y/k,
    w0(r)=c sin(kr−x)/(kr), I0=c j0(kr).

The exact arithmetic in `../RESONANT_SCHUR_ADDENDUM.md` proves 0<x<1, y²<56, and that the COMPLETE reference shell Dirichlet eigenspace at k² consists of degree0 and degree3, with dimension8. Its axisymmetric subspace about d has dimension2. That complete proof and its exact rational certificate were read; no exhaustion is assumed from an approximate spectrum.

For n≥0 define

    α_n=(2n+1)i^n−c 1_(n=0),
    v_n(r)=Re(e^(ix)α_n)j_n(kr)+Im(e^(ix)α_n)y_n(kr),
    W_N(r,θ)=Σ_(n≤N) v_n(r)P_n(θ·d).

For positive ε let the two actual whole nodal walls be the small real branches

    w0(r_j+f_j(θ))+εW_N(r_j+f_j(θ),θ)=0,
    r_a=a, r_b=b.                                      (1)

The exact field e^(−ix)(w0+εW_N) is the actual common total field for these two obstacles under the auxiliary incidence (1−ε)I0+εp_N. All its singularities lie at the origin inside both obstacles. The incidence tested for physical return is the COMPLETE

    Iε=(1−ε)I0+ε exp(ikX·d),                          (2)

with its entire infinite plane expansion restored. No equality for(2) is assumed.

R6 `NODAL_FULL_TAIL_RETURN_PROOF.md` and R4 `NODAL_MOVING_CUTOFF_RETURN_PROOF.md`, both read in full, construct the whole real smooth nodal graphs and give uniform fixed-collar estimates. The present new argument computes the actual high-frequency quadratic spectral term, keeps the full axisymmetric complement, and controls its moving-cutoff remainder. It asserts simplicity only in the invariant axisymmetric subspace. Nonaxisymmetric shell eigenfunctions are retained in the full problem and are not claimed absent.

## 2. The complete axisymmetric two-dimensional cluster

Use the fixed-shell form and Riesz construction in R4 Sections3–4, now on the closed subspace of H0¹(Ω0) invariant under rotations fixing d. Radial collar extensions of axisymmetric f commute with these rotations, so the full pullback energy and mass operators, their inverse square roots, and their contour resolvents preserve that subspace. At f=0 the isolated k² cluster in this subspace has rank2, not a selected rank2 truncation of a larger axisymmetric cluster.

The resulting real symmetric matrix L_f has exactly the TWO complete axisymmetric eigenvalues in that spectral window. Its construction uses the whole compact operator and the whole complementary resolvent. It is analytic on one fixed small C¹ graph ball. The matrix inverses, inverse square roots and contour resolvents are norm-convergent power series there; differentiating three times on a smaller ball gives a uniform third derivative. Thus

    tr L_f=2k²+T1[f]+T2[f,f]+O(||f||_(C¹)³),             (3)

where T1,T2 are fixed continuous real multilinear forms. The constant is independent of N.

The uniform third derivative here requires only the fixed C¹ graph norm: the pullback coefficient matrices depend analytically on the first derivative of a bounded-linear collar extension of f. Every differentiated inverse or contour resolvent is a finite sum of products of those uniformly bounded coefficient derivatives and inverses on the same fixed ball. Neither a spectral gap depending on N nor derivatives of order N enter that bound.

One of these two eigenvalues is EXACTLY k² on every nodal graph(1), because w0+εW_N is a nonzero real axisymmetric Dirichlet eigenfunction there. It is nonzero on a fixed interior patch for small ε||W_N||. Consequently

    Λ(ε,N):=tr L_(f_(ε,N))−2k²                         (4)

is exactly the excess over k² of the other axisymmetric eigenvalue, whether or not the two eigenvalues coincide. No choice of a differentiable eigenvector through the double eigenvalue is needed to define this scalar.

The first coefficient is the exact m=0 Hadamard slope

    μ0<0,                                               (5)

independent of N≥6. Indeed it is −B_00/G3 in the notation of the Schur proof, with G3>0 and the normalized B_00 in (165903,165904). The radial row is zero, not removed. Only degrees≤6 enter this first derivative.

## 3. The true nodal displacement and a uniform cubic remainder

Write q_j=w0'(r_j)=c/r_j. For any fixed finite real Helmholtz field v, the nodal displacement for w0+t v has expansion

    f_j(t)=t h_j+t² z_j+O(t³ M³),
    h_j=−v(r_j)/q_j,
    z_j=−[h_j ∂r v(r_j)+(1/2)h_j² w0''(r_j)]/q_j.       (6)

Here the error is in C¹, uniformly whenever |t|M is small, where M bounds a fixed C^4 collar norm of v plus1. To justify uniformity, differentiate the exact equation w0(r_j+f)+t v(r_j+f)=0 three times in t. The denominator w0'(r_j+f)+t v_r(r_j+f) stays bounded away from zero. Product, chain and quotient rules give ||∂t^p f||_(C¹)≤C M^p for p=1,2,3 on |t|M small; one angular derivative requires at most four derivatives of v. Taylor's integral remainder proves(6). The same estimates ensure the nodal graphs exist on this interval. This is a genuine moving-cutoff bound, not fixed-N little-o notation.

More explicitly, taking one angular derivative after the third t derivative uses at most v_(rrrθ), and all additional factors are products of derivatives of f of already bounded orders divided by the same nonzero denominator. Thus C^4 on ONE fixed collar is sufficient for the asserted C¹ third-order remainder; no analytic composition theorem on a finite-regularity Banach space and no N-dependent smooth norm is invoked.

For v=W_N the explicit Bessel/Legendre collar estimates give M_N≤C K^N D_N, D_N=(2N−1)!!. Combining(3),(6) yields

    Λ(ε,N)=ε μ0+ε² Q_N+R_(ε,N),
    |R_(ε,N)|≤C ε³ K^(3N) D_N³.                        (7)

Q_N is the complete quadratic coefficient for the actual nodal path. It includes the second displacement z and the full complementary eigenfunction response. Constants are fixed before N and ε are chosen. The first coefficient is(5).

## 4. Exact second coefficient for high angular inputs

Let ψ(r,θ)=f3(r)Y30(θ), where Y30=√(7/(4π))P3(θ·d), f3 is any nonzero real degree-three radial shell eigenfunction, and

    G3=∫_a^b f3(r)² r² dr>0,
    ρ_j=f3'(r_j)/q_j=r_j f3'(r_j)/c.

Take first v=v_n(r)P_n, with n≥10. Its first spectral matrix on the full reference E is zero: products of degree0 and3 have degree at most6. The first physical correction ψ1 solves (Δ+k²)ψ1=0 in the ENTIRE shell with boundary value

    ψ1(r_j,θ)=ρ_j v_n(r_j)P_n(θ·d)Y30(θ).              (8)

Its angular degrees are n−3,n−1,n+1,n+3. They all lie outside E and are nonresonant. For each degree the radial solution is the exact two-endpoint Bessel solution. This is the whole complementary response for this input, including its entire radial spectral content, not an outgoing exterior replacement or a selected radial mode. Choosing ψ1 orthogonal to E fixes its otherwise possible resonant addition.

For an expansion ψ+tψ1+t²ψ2 and λ=k²+t²λ2+..., the exact second boundary value is

    ψ2(r_j)=−h_j ψ1_r−z_j f3'(r_j)Y30
                     −(1/2)h_j² f3''(r_j)Y30
       =−h_j[ψ1_r−ρ_j v_n'(r_j)P_nY30].                (9)

The last equality is exact: w0''(r_j)=−2q_j/r_j and f3''(r_j)=−2f3'(r_j)/r_j on both zero walls. The true nodal z_j cancels the curvature term. Omitting z_j would give a different, incorrect leading symbol.

Green's identity with (−Δ−k²)ψ2=λ2ψ gives

    λ2 G3=∫_∂Ω0 ψ2 ∂νψ.                               (10)

At the inner wall ν=−e_r; at the outer wall ν=e_r. This fixes the sign. The radial branch is exactly pinned: for ψ proportional to w0, ψ1 is the same multiple of v, and(9) is zero. Thus the radial row/column of the second effective matrix is zero. In the axisymmetric rank2 cluster, λ2 is precisely the coefficient of the scalar(4).

The radial assertion is also explicit in the full reduced matrix, including possible basis changes. For pure high inputs or their sums, the first reduced matrix K1 is zero on the complete reference E. Write the exact pinned eigenvector in the fixed reduced coordinates as e0+t e1+O(t²), where e0 is the radial vector, and L(t)=k²Id+t²K2+O(t³). The exact equation L(t)e(t)=k²e(t) gives K2e0=0. Symmetry gives e0^T K2=0 as well. Hence it is the whole radial row and column that vanish, not only a single Rayleigh quotient; polarization preserves this assertion for high-high mixed coefficients.

Polarization gives the exact quadratic form for a sum of high modes. Introduce σ_a=−1,σ_b=1 and the two-by-two radial map

    D_l=k [[j_l'(x),y_l'(x)],[j_l'(y),y_l'(y)]]
            [[j_l(x),y_l(x)],[j_l(y),y_l(y)]]^(-1),
    S_l=diag(−a²,b²) D_l.                              (11)

The primes in(11) differentiate the Bessel argument. S_l is symmetric by the radial Wronskian. It maps the two COMPLETE boundary values to weighted outward normal derivatives. For one mode n let v=(v_n(a),v_n(b)) and z=diag(ρ_a,ρ_b)v. If P_nY30=Σ_l g_(n,l)Y_l0, formulae(9)–(10) give the exact numerator

    G3 Q_nn=Σ_l g_(n,l)²
       [z^T S_l z−Σ_j σ_j r_j² ρ_j² v_n(r_j)v_n'(r_j)]. (12)

For n,m the corresponding symmetric bilinear expression replaces the second term by one half the sum with n and m interchanged and uses g_(n,l)g_(m,l). Both walls and the exact shell complement remain in this formula.

## 5. Inner dominance, with both actual phase parities retained

For n≥1,

    v_n(r)=(2n+1)[cos(x+nπ/2)j_n(kr)
                              +sin(x+nπ/2)y_n(kr)].     (13)

For even n the absolute sine coefficient is sin x; for odd n it is cos x. Both are fixed strictly positive numbers because 0<x<1. Neither parity can be discarded. At each fixed positive z, the convergent Bessel series give

    y_n(z)=−D_n z^(−n−1)(1+O(1/n)),
    j_n(z)=z^n/[(2n+1)D_n](1+O(1/n)).                  (14)

The estimates, and any fixed finite number of their radial derivatives, are uniform on fixed compact positive intervals. In particular, writing A_n=v_n(a),

    |A_n|=(2n+1)|sin(x+nπ/2)|D_n x^(−n−1)(1+O(1/n)),
    v_n(b)/A_n=(a/b)^(n+1)(1+O(1/n)),
    |A_(n−1)/A_n|≤C/n.                                (15)

The regular j_n term is smaller than any inverse power of n relative to the y_n term. The ratio in the second line has this accuracy because the same nonzero sine coefficient occurs at both walls.

The exact matrix(11), the Wronskian and(14) give, with q=a/b<1,

    (S_l)_aa=Λ_l+O(l q^(2l)),
    (S_l)_ab=O(l q^l),   (S_l)_bb=O(l),
    Λ_l=−a²k y_l'(x)/y_l(x).                           (16)

Fixed powers of a,b have been absorbed in constants. For example solve with value1 at a and0 at b by the combination y_l(kr)−[y_l(y)/j_l(y)]j_l(kr); its derivative-to-value ratio differs from k y_l'(x)/y_l(x) by O(l q^(2l)). The same explicit inverse gives the other two bounds. Equations(15)–(16) prove that all outer and cross-wall contributions to(12), and their polarized versions with |n−m|≤6, are bounded by C|A_n A_m| times a fixed polynomial in n times q^(2n−6). They are exponentially smaller than |A_n A_m|n^(−5); they have not been set to zero.

One further term of the exact y_l series gives

    Λ_l=a(l+1)−k²a³/(2l−1)
          −k^4 a^5/[(2l−1)²(2l−3)]+O(l^(−4)).         (17)

For completeness write y_l(z)=−D_l z^(−l−1)(1+A z²+B z^4+C z^6+...), with A=1/[2(2l−1)], B=1/[8(2l−1)(2l−3)] and C=1/[48(2l−1)(2l−3)(2l−5)]. Logarithmic differentiation gives z²/(2l−1) and z^4/[(2l−1)²(2l−3)] in z y_l'/y_l. Its z^6 coefficient is 6C−6AB+2A³=2/[(2l−1)³(2l−3)(2l−5)]=O(l^(−5)), so no additional order-l^(−3) term is hidden there. The remaining convergent series and its differentiated tail are O(l^(−4)) after expanding to four fixed powers; their ratios are bounded by C/l until the alternating tail, which is smaller than every inverse power. This proves(17). For bounded integer shifts, the omitted rational z^4 term changes by O(l^(−4)). Thus using only the first two displayed terms in weighted differences incurs O(n^(−5)), because each angular product weight is O(1/n).

## 6. Exact angular cancellation and its sign

Expand

    P_n P3=Σ_(s=−3,−1,1,3) c_s(n)P_(n+s),
    g_(n,n+s)²=7 c_s(n)²/[2(n+s)+1].                   (18)

All c_s are exact rational functions of n, obtained by three applications of

    tP_l=[(l+1)P_(l+1)+lP_(l−1)]/(2l+1),
    P3(t)=(5t³−3t)/2.

The accompanying standard-library Fraction script expands these exact rational functions at t=1/n, not floating point eigenvalues. It proves the following rational coefficients by exact additions and multiplications:

    Σ_s s g_(n,n+s)²=−2709/(512n^4)+O(n^(−5)),
    Σ_s s²g_(n,n+s)²=819/(128n)+O(n^(−2)),
    Σ_s [1/(2n−1)−1/(2n+2s−1)]g_(n,n+s)²
                          =−819/(256n^4)+O(n^(−5)).     (19)

In the first and third lines the coefficients of n^(−1),n^(−2),n^(−3) are EXACTLY zero. The remainders are rigorous rational-function asymptotics: the denominators in(18) are products of 2n plus fixed integers, so their Taylor series converge for |1/n| below a fixed positive radius.

Combining(12),(16)–(19), the actual single-mode quadratic coefficient is

    Q_nn=−C_* A_n²/n^4 (1+O(1/n)),
    C_*=(ρ_a²/G3)[2709a/512+819k²a³/256]>0.             (20)

This sign includes the leading Bessel correction. Keeping only the planar principal normal symbol would miss a contribution of the SAME order in this axisymmetric calculation.

For mixed modes n,m, the Gaunt supports overlap only when n−m is even and |n−m|≤6. Put m=n−j, j=2,4,6. The inner polarized difference has the weights

    g_(n,l)g_(m,l)[Λ_l−(Λ_n+Λ_m)/2].                   (21)

The exact recurrence script proves that the coefficients through n^(−3) vanish here too. The n^(−4) principal coefficients for j=2,4,6 are respectively

    −945/256,  −1575/1024,  0,

and the n^(−4) coefficients multiplying k²a³ are respectively

    −567/1024,  +315/512,  +1575/1024.                 (22)

These mixed contributions need not have a common sign; in addition A_n A_m may have either sign. The useful conclusion is the uniform bound

    |Q_nm|≤C |A_n A_m|/(max(n,m))^4                  (23)

for all sufficiently large n,m. There are only four allowed gaps, so the rational remainders are uniform. All forbidden gaps give zero exactly, rather than merely a small tail.

## 7. Why all remaining quadratic terms are controlled

The high-high coefficients above are coefficients of the COMPLETE scalar Taylor coefficient Q_N, not a surrogate quadratic form: they were obtained by polarization of the actual nodal path and the exact complementary boundary problem. Any terms involving one of finitely many low degrees contribute only finitely many additional coefficients. There is no unbounded high-low coupling hidden in the Riesz projection.

Here is the precise selection argument for that last assertion. The first boundary perturbation of ψ=f3Y30 by degree m has angular degrees between |m−3| and m+3; its inhomogeneous spectral forcing, when present, has degree3. The reduced reference resolvent is diagonal in angular degree. The first correction to the pinned radial vector has exactly the input degrees. The mixed second boundary terms multiply one first input by the other first correction and pair against degree0 or3. Each nonzero angular integral therefore requires |n−m|≤6 (and the corresponding parity); the terms containing first eigenvalue coefficients pair a high angular correction with degree0 or3 and vanish when that high degree exceeds6. Normalization terms have the same zero angular pairings. Thus a fixed low mode interacts only with finitely many neighboring degrees. The exact radial pin removes its trace contribution; it does not delete any complement. Equivalently these are all terms obtained by differentiating the full rank2 Riesz trace twice, with the same angular selection. This argument also covers any low direction whose first splitting happens to vanish, since the trace and its derivatives are defined without eigenbranch choices.

Choose one fixed large cutoff n0 beyond the estimates above. The contribution from pairs with min(n,m)≤n0 is consequently a fixed constant for N≥n0+6. For all other pairs use(20),(23). Equation(15) implies that for N/2≤n<N, |A_n/A_N|≤(C/N)^(N−n), after enlarging C. The sum below N/2 is smaller than every inverse power of N relative to |A_N|, by the same recurrence ratio and the fixed finite initial segment. Hence

    Σ_(n,m≤N,(n,m)≠(N,N)) |Q_nm|
                         ≤C A_N²/N^6+O(1),             (24)

where a symmetric double sum may count each mixed pair twice without changing the bound. To see the top off-diagonal order explicitly, N and N−1 cannot interact by parity; the first possible pair is N,N−2 and its amplitude ratio is O(N^(−2)). The next diagonal is N−1,N−1 with squared ratio O(N^(−2)). Their coefficient bound is O(N^(−4)); every lower pair is smaller. No sign assumption on mixed entries is needed.

Consequently the COMPLETE quadratic coefficient is

    Q_N=−C_* A_N²/N^4 (1+O(1/N))<0                    (25)

for all sufficiently large N. This retains the actual even and odd plane coefficients and the entire nodal eigenfunction W_N.

## 8. The uniform actual remainder at the critical cutoff

Take the R6 critical cutoff, the smallest N with D_N≥ε^(−1/2). Then

    ε^(−1/2)≤D_N<(2N−1)ε^(−1/2),
    N=o(log(1/ε)),  K^N=ε^(−o(1)).                     (26)

Equation(15) gives A_N² comparable, with fixed positive constants, to N² D_N² x^(−2N−2). Therefore the actual cubic remainder in(7) obeys

    |R_(ε,N)|/[ε² A_N²/N^4]
         ≤C ε D_N N² (K³x²)^N
         ≤C ε^(1/2) N³ (K³x²)^N →0.                 (27)

The whole graphs exist since εK^N D_N→0. By(5),(25),(27), both the linear term ε μ0 and the quadratic term ε² Q_N are strictly negative, and the remainder is negligible relative to the latter. Thus

    Λ(ε,N)<0                                         (28)

for every sufficiently small positive ε at the critical cutoff. One exact axisymmetric eigenvalue remains k²; the other is strictly below k². The COMPLETE real AXISYMMETRIC eigenspace at k² is exactly one-dimensional. No statement about additional nonaxisymmetric eigenvalues at k² follows or is needed.

More generally the same proof applies whenever N→∞ and ε D_N K_*^N→0 for one sufficiently large fixed K_*>1. This absorbs the polynomial factors in(27) and the graph-existence constants. In particular every cutoff D_N=ε^(−aExp+o(1)) with fixed 0<aExp<1 satisfies this condition. This optional extension still assumes ε>0: for negative ε the first and second terms may compete. At the literal critical choice(26) the quadratic term also dominates the linear term because εD_N² x^(−2N)/N²→∞, but no negative-parameter conclusion is needed here.

## 9. Return to the complete actual incidence

The two nodal obstacles and the complete incident field(2) are invariant under rotations fixing d. By outgoing exterior uniqueness each actual total field for(2) is axisymmetric. Suppose their complete complex far fields agree. Rellich gives equality on the outer exterior; the inner-obstacle total field U consequently vanishes on BOTH whole nodal walls. Its real and imaginary parts belong to the complete axisymmetric shell eigenspace at k², which is one-dimensional by(28). Hence U=zψ_real on the open shell, for a nonzero complex constant z and one real eigenfunction.

U cannot be zero on the shell: unique continuation would make it zero on the connected inner exterior, impossible because its nonzero plane component εp_d cannot be canceled at infinity by the radial I0 and an outgoing scattered field. Choosing the phase of z and applying unique continuation to Im(e^(−i arg z)U) gives a real-phase total field on that entire exterior. Along X=rd, however,

    Im(e^(−i arg z)U(rd))
       =ε sin(kr−arg z)+O(1/r),

which cannot vanish for all large r. This contradiction uses the complete plane tail and the actual outgoing solution. Therefore the complete restored far fields are unequal for these same actual nodal obstacles.

At the critical cutoff, R6's separate complete-response estimate still gives their upper bound O(ε^(2−o(1))). The result here adds strict nonzero response for this specified family; it is not a lower rate bound and not original arbitrary-obstacle uniqueness.

## 10. Dependencies, computation and first remaining arrow

The carrying local dependencies are the complete R3 exact rank/exhaustion proof, R4 fixed-chart full Riesz proof and whole-wall construction, and R6 exact whole nodal pair and full restored-tail response proof, all read. Higher uniform derivatives, true nodal displacement, the complete high-mode complement, all angular coefficients and cubic comparison are supplied above. The new native arXiv theorem search was performed; its genuine unrelated results are saved in `SEARCH_RAW.json` and no retrieved theorem is imported. No new external theorem is used to stand in for the calculation.

`gaunt_axisymmetric_exact.py` uses only Python standard-library rational arithmetic. It reconstructs the exact Legendre recurrence and prints every coefficient through order7, including the mixed terms with both signs. `gaunt_axisymmetric_exact.json` is its real output. These are exact algebraic identities; they are not a numerical PDE or eigenvalue computation. The large-n remainder bounds are justified in the proof rather than inferred from a finite sample. The previously frozen packets remain byte-preserved.

The first unproved original arrow is a static exclusion or an exact admissible realization for an arbitrary original coefficient-one-plane pair, without assuming this radial seed, axisymmetry or its finite-field nodal construction. No construction at ε=1 is provided. This author proof has not been independently reviewed or sent to a verifier.

# Main scoped theorem

## statement

For the exact fixed k,d,x,y,a,b,c and actual whole nodal graph pair(1), choose for each sufficiently small positive ε the smallest integer N with (2N−1)!!≥ε^(−1/2). Then the complete real axisymmetric Dirichlet k² eigenspace of the actual intervening shell has dimension exactly one. The two actual distinct smooth nested sound-soft obstacles therefore have unequal complete complex far fields under the SAME COMPLETE incidence (1−ε)c j0(k|X|)+ε exp(ikX·d). With R6's physical-response estimate, their full residual is strictly positive and at most ε^(2−o(1)). They retain exact equal far fields for the explicitly auxiliary truncated incidence (1−ε)I0+εp_N.

The spectral and nonmatching conclusions also hold for any positive sequence ε→0,N→∞ satisfying εD_N K_*^N→0 with a fixed sufficiently large K_*, in particular D_N=ε^(−aExp+o(1)) for every fixed 0<aExp<1. No simplicity assertion is made about nonaxisymmetric shell modes, and no uniqueness assertion is made for arbitrary original-plane obstacles.

## proof

Sections2–3 retain the complete axisymmetric cluster and pinned eigenfunction and give the uniform cubic Taylor formula. Sections4–7 compute its actual complete quadratic coefficient with exact complementary shell response, prove the principal cancellation through order N^(−3), and establish its strictly negative top-mode dominance. Section8 controls the full moving-cutoff remainder and leaves exactly one axisymmetric eigenvalue at k². Section9 uses axisymmetry of the actual full incident response and unique continuation to rule out equal restored far fields, while R6 supplies the independent full-residual upper estimate. Every wall, actual phase coefficient, incident mode and complementary radial response is retained. This proves the scoped statement.

Original status: UNRESOLVED. Terminal verdict: CHECKPOINT.


---
# Exact computational carrying artifact: tasks/R3/resonant_schur_exact.py

```python
"""Finite exact interval/rational algebra for the actual l=0,3 seed block.

This does not solve or truncate the full nonlinear far-field residual.
It evaluates only a rigorously isolated leading finite-dimensional block.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
from pathlib import Path
import json

class I:
    def __init__(self,lo,hi=None):
        lo,hi=Q(lo),Q(lo if hi is None else hi)
        scale=1<<180
        # Outward dyadic rounding prevents enormous exact denominators.
        lower=(lo.numerator*scale)//lo.denominator
        upper=-((-hi.numerator*scale)//hi.denominator)
        self.lo,self.hi=Q(lower,scale),Q(upper,scale)
    def __add__(s,t):
        t=t if isinstance(t,I) else I(t)
        return I(s.lo+t.lo,s.hi+t.hi)
    __radd__=__add__
    def __neg__(s): return I(-s.hi,-s.lo)
    def __sub__(s,t): return s+-as_i(t)
    def __rsub__(s,t): return as_i(t)+-s
    def __mul__(s,t):
        t=as_i(t); v=[s.lo*t.lo,s.lo*t.hi,s.hi*t.lo,s.hi*t.hi]
        return I(min(v),max(v))
    __rmul__=__mul__
    def inv(s):
        assert s.lo*s.hi>0
        return I(1/s.hi,1/s.lo)
    def __truediv__(s,t): return s*as_i(t).inv()
    def __rtruediv__(s,t): return as_i(t)*s.inv()
    def __pow__(s,n):
        if n<0:return s.inv()**(-n)
        out=I(1)
        for _ in range(n):out=out*s
        return out
    def sign(s):
        return '+' if s.lo>0 else '-' if s.hi<0 else '?'
    def data(s):
        floor=s.lo.numerator//s.lo.denominator
        coarse=[floor,floor+1] if s.hi<floor+1 else None
        return {'lo':str(s.lo),'hi':str(s.hi),'coarse_unit_interval':coarse,'display':[float(s.lo),float(s.hi)],'sign':s.sign()}
def as_i(x): return x if isinstance(x,I) else I(x)
def sqrt_q(q,bits=180):
    n=isqrt((q.numerator << (2*bits))//q.denominator)
    return I(Q(n,1<<bits),Q(n+1,1<<bits))
def sqrt_i(v): return I(sqrt_q(v.lo).lo,sqrt_q(v.hi).hi)
def atan_inv(n,terms):
    s=sum(((-1)**j)*Q(1,(2*j+1)*n**(2*j+1)) for j in range(terms))
    t=((-1)**terms)*Q(1,(2*terms+1)*n**(2*terms+1))
    return I(min(s,s+t),max(s,s+t))
pi=16*atan_inv(5,38)-4*atan_inv(239,12)
tan_four=Q(120,119)
assert (tan_four-Q(1,239))/(1+tan_four*Q(1,239))==1
length=2*pi
sigma=(-15+sqrt_i(40*length**2-375))/4
x=(-length+sqrt_i(length**2+4*sigma))/2
y=x+length
assert x.lo>0 and x.hi<1 and (y*y).hi<56

def sl(l,z):
    real,imag=I(0),I(0)
    for m in range(l+1):
        c=Q(factorial(l+m),factorial(m)*factorial(l-m)*2**m)/z**m
        if m%4==0:real+=c
        elif m%4==1:imag+=c
        elif m%4==2:real-=c
        else:imag-=c
    return real,imag
det={}
for ell in [1,2,4,5,6]:
    xr,xi=sl(ell,x); yr,yi=sl(ell,y)
    value=xr*yi-xi*yr
    assert value.sign()!='?'
    det[str(ell)]=value.data()

ratio=(6*y*y-15)/(6*x*x-15)*(x/y)**4
gamma=x*x/(y*y*ratio*ratio)
def H(ell,z):
    return {2:-15/z,4:-90/z+945/z**3,6:-273/z+16380/z**3-135135/z**5}[ell]
weights={ell:gamma*H(ell,y)-H(ell,x) for ell in [2,4,6]}

def add(a,b):
    out=[Q(0)]*max(len(a),len(b))
    for i,c in enumerate(a):out[i]+=c
    for i,c in enumerate(b):out[i]+=c
    return out
def scale(a,c):return [c*t for t in a]
def mul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,d in enumerate(b):out[i+j]+=c*d
    return out
def diff(a):return [Q(i)*a[i] for i in range(1,len(a))]
def integral(a):return sum(Q(2)*c/Q(i+1) for i,c in enumerate(a) if i%2==0)
def legendre(l):
    p0,p1=[Q(1)],[Q(0),Q(1)]
    if l==0:return p0
    for n in range(1,l):
        p2=scale(add(scale([Q(0)]+p1,Q(2*n+1)),scale(p0,-Q(n))),Q(1,n+1))
        p0,p1=p1,p2
    return p1

gaunt={}; eig={}
for m in range(4):
    p=legendre(3)
    for _ in range(m):p=diff(p)
    density=mul(p,p)
    for _ in range(m):density=mul(density,[Q(1),Q(0),Q(-1)])
    den=integral(density)
    coefficients={ell:integral(mul(density,legendre(ell)))/den for ell in [2,4,6]}
    value=sum((weights[ell]*coefficients[ell] for ell in [2,4,6]),I(0))
    assert value.sign()!='?'
    gaunt[str(m)]={str(ell):str(c) for ell,c in coefficients.items()}
    eig[str(m)]={'multiplicity':1 if m==0 else 2,**value.data()}

out={
 'scope':'Exact leading resonant block only; full physical residual retained outside this calculation',
 'arithmetic':'Fractions and rigorous interval operations; displayed decimals are not proof',
 'pi_bound':pi.data(),'x':x.data(),'y':y.data(),
 'nonresonant_low_degree_determinants_without_positive_factor':det,
 'all_shell_resonant_degrees':[0,3],
 'high_degree_exclusion':'y^2<56 and l(l+1)>=56 for l>=7',
 'R3':ratio.data(),'gamma':gamma.data(),
 'dimensionless_even_control_weights':{str(l):v.data() for l,v in weights.items()},
 'normalized_Gaunt_coefficients':gaunt,
 'normalized_degree3_eigenvalues':eig,
 'radial_row':'EXACTLY_ZERO by analytic complete-wall calculation, not rounded numerically',
 'leading_full_resonant_block_rank':7,
 'leading_full_resonant_block_dimension':8,
}
base=Path(__file__).resolve().parent
(base/'RESONANT_SCHUR_EXACT.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
summary={k:out[k] for k in ['scope','all_shell_resonant_degrees','normalized_Gaunt_coefficients','radial_row','leading_full_resonant_block_rank','leading_full_resonant_block_dimension']}
summary['x_display']=out['x']['display']
summary['eigenvalue_signs']={m:v['sign'] for m,v in eig.items()}
summary['eigenvalue_displays']={m:v['display'] for m,v in eig.items()}
print(json.dumps(summary,indent=2))

```


---
# Exact computational carrying artifact: tasks/R3/RESONANT_SCHUR_EXACT.json

```json
{
  "scope": "Exact leading resonant block only; full physical residual retained outside this calculation",
  "arithmetic": "Fractions and rigorous interval operations; displayed decimals are not proof",
  "pi_bound": {
    "lo": "300904795802712075231874593570377638114371503680268703/95780971304118053647396689196894323976171195136475136",
    "hi": "1203619183210848300927498374281510552457486014721074817/383123885216472214589586756787577295904684780545900544",
    "coarse_unit_interval": [
      3,
      4
    ],
    "display": [
      3.141592653589793,
      3.141592653589793
    ],
    "sign": "+"
  },
  "x": {
    "lo": "135013758498883429262080387850406662010214279274706703/191561942608236107294793378393788647952342390272950272",
    "hi": "1080110067991067434096643102803253296081714234197653671/1532495540865888858358347027150309183618739122183602176",
    "coarse_unit_interval": [
      0,
      1
    ],
    "display": [
      0.7048047052592302,
      0.7048047052592302
    ],
    "sign": "+"
  },
  "y": {
    "lo": "1338632941709731730189578762131917214467700293995781515/191561942608236107294793378393788647952342390272950272",
    "hi": "10709063533677853841516630097055337715741602351966252207/1532495540865888858358347027150309183618739122183602176",
    "coarse_unit_interval": [
      6,
      7
    ],
    "display": [
      6.987990012438817,
      6.987990012438817
    ],
    "sign": "+"
  },
  "nonresonant_low_degree_determinants_without_positive_factor": {
    "1": {
      "lo": "-977525334605846340947572468476667561386410773649455535/766247770432944429179173513575154591809369561091801088",
      "hi": "-1955050669211692681895144936953335122772821547298910971/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        -2,
        -1
      ],
      "display": [
        -1.2757300866970565,
        -1.2757300866970565
      ],
      "sign": "-"
    },
    "2": {
      "lo": "-9437711392749128066957753763749354357577460034201818979/1532495540865888858358347027150309183618739122183602176",
      "hi": "-1179713924093641008369719220468669294697182504275227285/191561942608236107294793378393788647952342390272950272",
      "coarse_unit_interval": [
        -7,
        -6
      ],
      "display": [
        -6.158394031878646,
        -6.158394031878646
      ],
      "sign": "-"
    },
    "4": {
      "lo": "631931893364960171405440501300439995356068105353302308755/1532495540865888858358347027150309183618739122183602176",
      "hi": "315965946682480085702720250650219997678034052676651300247/766247770432944429179173513575154591809369561091801088",
      "coarse_unit_interval": [
        412,
        413
      ],
      "display": [
        412.3548007245142,
        412.3548007245142
      ],
      "sign": "+"
    },
    "5": {
      "lo": "10310128706401343780313430482558777469663533828799156118989/1532495540865888858358347027150309183618739122183602176",
      "hi": "10310128706401343780313430482558777469663533828799170352679/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        6727,
        6728
      ],
      "display": [
        6727.672891352054,
        6727.672891352054
      ],
      "sign": "+"
    },
    "6": {
      "lo": "15964182825855416220760249502271748665671541994520767822985/191561942608236107294793378393788647952342390272950272",
      "hi": "127713462606843329766081996018173989325372335956167906700327/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        83336,
        83337
      ],
      "display": [
        83336.92281719972,
        83336.92281719972
      ],
      "sign": "+"
    }
  },
  "all_shell_resonant_degrees": [
    0,
    3
  ],
  "high_degree_exclusion": "y^2<56 and l(l+1)>=56 for l>=7",
  "R3": {
    "lo": "-3667846590399629228251561456125837121243485604742443/1532495540865888858358347027150309183618739122183602176",
    "hi": "-3667846590399629228251561456125837121243485604742419/1532495540865888858358347027150309183618739122183602176",
    "coarse_unit_interval": [
      -1,
      0
    ],
    "display": [
      -0.0023933815744267856,
      -0.0023933815744267856
    ],
    "sign": "-"
  },
  "gamma": {
    "lo": "1360750102268692145918040715376592709183091148702954353547/766247770432944429179173513575154591809369561091801088",
    "hi": "1360750102268692145918040715376592709183091148702976695337/766247770432944429179173513575154591809369561091801088",
    "coarse_unit_interval": [
      1775,
      1776
    ],
    "display": [
      1775.8617444326692,
      1775.8617444326692
    ],
    "sign": "+"
  },
  "dimensionless_even_control_weights": {
    "2": {
      "lo": "-5809193694386273218105038597487758436357685243055356294347/1532495540865888858358347027150309183618739122183602176",
      "hi": "-5809193694386273218105038597487758436357685243055260297901/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        -3791,
        -3790
      ],
      "display": [
        -3790.6757569447605,
        -3790.6757569447605
      ],
      "sign": "-"
    },
    "4": {
      "lo": "-31454845434086050433840006457410481318880268427716544532237/1532495540865888858358347027150309183618739122183602176",
      "hi": "-31454845434086050433840006457410481318880268427716088384237/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        -20526,
        -20525
      ],
      "display": [
        -20525.24434512447,
        -20525.24434512447
      ],
      "sign": "-"
    },
    "6": {
      "lo": "280474430332321903733351412221722014956281946413897582619039/383123885216472214589586756787577295904684780545900544",
      "hi": "1121897721329287614933405648886888059825127785655590949328897/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        732072,
        732073
      ],
      "display": [
        732072.4213627364,
        732072.4213627364
      ],
      "sign": "+"
    }
  },
  "normalized_Gaunt_coefficients": {
    "0": {
      "2": "4/15",
      "4": "2/11",
      "6": "100/429"
    },
    "1": {
      "2": "1/5",
      "4": "1/33",
      "6": "-25/143"
    },
    "2": {
      "2": "0",
      "4": "-7/33",
      "6": "10/143"
    },
    "3": {
      "2": "-1/3",
      "4": "1/11",
      "6": "-5/429"
    }
  },
  "normalized_degree3_eigenvalues": {
    "0": {
      "multiplicity": 1,
      "lo": "254246439231776829611538060534867573134081115236344078630357/1532495540865888858358347027150309183618739122183602176",
      "hi": "254246439231776829611538060534867573134081115236344332176519/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        165903,
        165904
      ],
      "display": [
        165903.54258918288,
        165903.54258918288
      ],
      "sign": "+"
    },
    "1": {
      "multiplicity": 2,
      "lo": "-99125490570300736617434447624857098389125310964549867269971/766247770432944429179173513575154591809369561091801088",
      "hi": "-198250981140601473234868895249714196778250621929099592570557/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        -129365,
        -129364
      ],
      "display": [
        -129364.8013021858,
        -129364.8013021858
      ],
      "sign": "-"
    },
    "2": {
      "multiplicity": 2,
      "lo": "21281656511876724380816789075892188575041921909434658469359/383123885216472214589586756787577295904684780545900544",
      "hi": "42563313023753448761633578151784377150083843818869387332559/766247770432944429179173513575154591809369561091801088",
      "coarse_unit_interval": [
        55547,
        55548
      ],
      "display": [
        55547.715329343635,
        55547.715329343635
      ],
      "sign": "+"
    },
    "3": {
      "multiplicity": 2,
      "lo": "-13998864522793839094167291321288344088957623326811184335077/1532495540865888858358347027150309183618739122183602176",
      "hi": "-13998864522793839094167291321288344088957623326811102899135/1532495540865888858358347027150309183618739122183602176",
      "coarse_unit_interval": [
        -9135,
        -9134
      ],
      "display": [
        -9134.685321749266,
        -9134.685321749266
      ],
      "sign": "-"
    }
  },
  "radial_row": "EXACTLY_ZERO by analytic complete-wall calculation, not rounded numerically",
  "leading_full_resonant_block_rank": 7,
  "leading_full_resonant_block_dimension": 8
}
```


---
# Exact computational carrying artifact: tasks/R3/critical_cutoff/gaunt_axisymmetric_exact.py

```python
"""Exact Laurent-at-infinity arithmetic for the actual P_N P_3 products.

This computes rational Taylor coefficients in t=1/N. No floating arithmetic,
eigenvalue solver, or symbolic algebra package is used.
"""
from fractions import Fraction as F
from pathlib import Path
import json

ORDER = 7

def const(a):
    return [F(a)] + [F(0)] * ORDER

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def neg(a):
    return [-x for x in a]

def mul(a,b):
    return [sum((a[j]*b[i-j] for j in range(i+1)), F(0)) for i in range(ORDER+1)]

def inv(a):
    if not a[0]:
        raise ValueError("Series denominator has zero constant")
    b=const(1/a[0])
    for i in range(1,ORDER+1):
        b[i]=-sum((a[j]*b[i-j] for j in range(1,i+1)),F(0))/a[0]
    return b

def ratlinear(a,b,c,d):
    return mul([F(a),F(b)]+[F(0)]*(ORDER-1),inv([F(c),F(d)]+[F(0)]*(ORDER-1)))

def a(shift):
    return ratlinear(1,shift+1,2,2*shift+1)

def b(shift):
    return ratlinear(1,shift,2,2*shift+1)

def times(q,s):
    return [F(q)*v for v in s]

# x^3 P_N expanded by three exact Legendre recurrences.
expansion={0:const(1)}
for _ in range(3):
    nxt={}
    for shift,series in expansion.items():
        for step,weight in ((1,a(shift)),(-1,b(shift))):
            target=shift+step
            nxt[target]=add(nxt.get(target,const(0)),mul(series,weight))
    expansion=nxt
c={s:times(F(5,2),v) for s,v in expansion.items()}
c[1]=add(c[1],times(F(-3,2),a(0)))
c[-1]=add(c[-1],times(F(-3,2),b(0)))

# P_N Y_30 = sum g_s Y_(N+s),0; g_s^2=7 c_s^2/(2N+2s+1).
t=[F(0),F(1)]+[F(0)]*(ORDER-1)
g2={s:times(7,mul(mul(v,v),mul(t,inv([F(2),F(2*s+1)]+[F(0)]*(ORDER-1))))) for s,v in c.items()}
S={p:const(0) for p in range(5)}
for p in S:
    for s,v in g2.items():
        S[p]=add(S[p],times(s**p,v))

assert S[1][:4]==[F(0)]*4
assert S[1][4] < 0
assert S[2][1] > 0

# Correction from the exact decaying Bessel logarithmic derivative:
# sum [1/(2N-1)-1/(2N+2s-1)] g_s^2.
J=const(0)
for s,v in g2.items():
    factor=mul(t,add(inv([F(2),F(-1)]+[F(0)]*(ORDER-1)),neg(inv([F(2),F(2*s-1)]+[F(0)]*(ORDER-1)))))
    J=add(J,mul(factor,v))
assert J[:4]==[F(0)]*4
assert J[4]==-S[2][1]/2

def shifted_c(base):
    expansion={base:const(1)}
    for _ in range(3):
        nxt={}
        for shift,series in expansion.items():
            for step,weight in ((1,a(shift)),(-1,b(shift))):
                target=shift+step
                nxt[target]=add(nxt.get(target,const(0)),mul(series,weight))
        expansion=nxt
    result={s:times(F(5,2),v) for s,v in expansion.items()}
    result[base+1]=add(result[base+1],times(F(-3,2),a(base)))
    result[base-1]=add(result[base-1],times(F(-3,2),b(base)))
    return result

cross={}
for gap in (2,4,6):
    cm=shifted_c(-gap)
    moment=const(0)
    bj=const(0)
    for s in sorted(set(c)&set(cm)):
        gp=times(7,mul(mul(c[s],cm[s]),mul(t,inv([F(2),F(2*s+1)]+[F(0)]*(ORDER-1)))))
        moment=add(moment,times(F(s)+F(gap,2),gp))
        middle=times(F(1,2),add(inv([F(2),F(-1)]+[F(0)]*(ORDER-1)),inv([F(2),F(-2*gap-1)]+[F(0)]*(ORDER-1))))
        correction=mul(t,add(middle,neg(inv([F(2),F(2*s-1)]+[F(0)]*(ORDER-1)))))
        bj=add(bj,mul(correction,gp))
    cross[str(gap)]={"principal_series":[str(v) for v in moment],"bessel_series":[str(v) for v in bj]}
    assert moment[:4]==[F(0)]*4
    assert bj[:4]==[F(0)]*4
    expected={2:(F(-945,256),F(-567,1024)),4:(F(-1575,1024),F(315,512)),6:(F(0),F(1575,1024))}
    assert (moment[4],bj[4])==expected[gap]

record={
    "method":"exact truncated power series in t=1/N using Fraction",
    "order":ORDER,
    "g_squared_series":{str(s):[str(x) for x in v] for s,v in sorted(g2.items())},
    "weighted_moment_series":{str(p):[str(x) for x in v] for p,v in S.items()},
    "bessel_correction_series":[str(x) for x in J],
    "N4_S1_limit":str(S[1][4]),
    "N_S2_limit":str(S[2][1]),
    "N4_bessel_correction_limit":str(J[4]),
    "neighboring_degree_cross_terms":cross,
    "second_shape_axisymmetric_bracket":"a*S1 + k^2*a^3*J + O(N^-5)",
    "leading_sign":"strictly negative for every fixed a>0 and k>0",
    "scope":"Isolated actual degree-N by degree-N quadratic coefficient; not the full moving-cutoff spectral shift."
}
out=Path(__file__).with_name("gaunt_axisymmetric_exact.json")
out.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
print(json.dumps(record,indent=2))

```


---
# Exact computational carrying artifact: tasks/R3/critical_cutoff/gaunt_axisymmetric_exact.json

```json
{
  "method": "exact truncated power series in t=1/N using Fraction",
  "order": 7,
  "g_squared_series": {
    "-3": [
      "0",
      "175/512",
      "-175/1024",
      "175/512",
      "175/512",
      "5075/4096",
      "24325/8192",
      "63175/8192"
    ],
    "-1": [
      "0",
      "63/512",
      "-63/1024",
      "189/512",
      "-189/1024",
      "4347/4096",
      "-4347/8192",
      "24003/8192"
    ],
    "1": [
      "0",
      "63/512",
      "-63/1024",
      "189/512",
      "-441/512",
      "9891/4096",
      "-52731/8192",
      "141435/8192"
    ],
    "3": [
      "0",
      "175/512",
      "-175/1024",
      "175/512",
      "-1225/1024",
      "17675/4096",
      "-126875/8192",
      "453775/8192"
    ]
  },
  "weighted_moment_series": {
    "0": [
      "0",
      "119/128",
      "-119/256",
      "91/64",
      "-973/512",
      "9247/1024",
      "-39907/2048",
      "170597/2048"
    ],
    "1": [
      "0",
      "0",
      "0",
      "0",
      "-2709/512",
      "2709/256",
      "-15687/256",
      "80577/512"
    ],
    "2": [
      "0",
      "819/128",
      "-819/256",
      "441/64",
      "-4473/512",
      "54747/1024",
      "-245007/2048",
      "1204497/2048"
    ],
    "3": [
      "0",
      "0",
      "0",
      "0",
      "-21609/512",
      "21609/256",
      "-129087/256",
      "666477/512"
    ],
    "4": [
      "0",
      "7119/128",
      "-7119/256",
      "3591/64",
      "-35973/512",
      "464247/1024",
      "-2090907/2048",
      "10509597/2048"
    ]
  },
  "bessel_correction_series": [
    "0",
    "0",
    "0",
    "0",
    "-819/256",
    "-819/256",
    "-18585/512",
    "-14175/256"
  ],
  "N4_S1_limit": "-2709/512",
  "N_S2_limit": "819/128",
  "N4_bessel_correction_limit": "-819/256",
  "neighboring_degree_cross_terms": {
    "2": {
      "principal_series": [
        "0",
        "0",
        "0",
        "0",
        "-945/256",
        "-945/128",
        "-2835/64",
        "-29295/256"
      ],
      "bessel_series": [
        "0",
        "0",
        "0",
        "0",
        "-567/1024",
        "-2835/1024",
        "-61047/4096",
        "-260379/4096"
      ]
    },
    "4": {
      "principal_series": [
        "0",
        "0",
        "0",
        "0",
        "-1575/1024",
        "-4725/512",
        "-26775/512",
        "-269325/1024"
      ],
      "bessel_series": [
        "0",
        "0",
        "0",
        "0",
        "315/512",
        "2835/512",
        "36855/1024",
        "52605/256"
      ]
    },
    "6": {
      "principal_series": [
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0"
      ],
      "bessel_series": [
        "0",
        "0",
        "0",
        "0",
        "1575/1024",
        "20475/1024",
        "757575/4096",
        "6099975/4096"
      ]
    }
  },
  "second_shape_axisymmetric_bracket": "a*S1 + k^2*a^3*J + O(N^-5)",
  "leading_sign": "strictly negative for every fixed a>0 and k>0",
  "scope": "Isolated actual degree-N by degree-N quadratic coefficient; not the full moving-cutoff spectral shift."
}

```


---
## Appendix A. Carrying exterior PDE foundations and normalization

This appendix records the exact elementary exterior facts used above. All boundaries in the selected theorem are compact C∞ boundaries, all real wave numbers are positive, and the real-frequency exterior is connected. These facts are not being inferred from a verifier verdict or from another author's summary.

### A1. Local regularity, traces and continuation

A weak H¹ solution of (Δ+k²)u=0 in an open set is smooth and real analytic there. One direct reduction is to V(x,t)=e^(kt)u(x), which is distributionally harmonic in four dimensions. Mollification, the harmonic mean-value identity and the Poisson formula on smaller balls give smoothness and convergent local power series; restrict t=0. A solution vanishing on an open subset of a connected domain therefore vanishes on that domain by continuation of its convergent power series along overlapping balls.

On a smooth boundary collar, the local elliptic estimate needed in section4 is: if z∈H¹, z has zero Dirichlet trace, and (Δ+k²)z=f with f∈H¹, then on every smaller collar

    ||z||_H³ <= C(||f||_H¹ + ||z||_H¹(larger collar)).

To obtain it, flatten the boundary in a finite C∞ atlas, multiply by an interior collar cutoff, and apply tangential difference quotients to the weak equation; the zero Dirichlet trace is preserved by tangential differentiation. The energy estimates control two tangential derivatives and their first gradients. In the flattened equation, the coefficient of the second normal derivative is bounded away from zero, so the equation recovers the two-normal derivative from tangential second derivatives, first derivatives and f. Differentiating that relation once, using the tangential bounds and f∈H¹, recovers all third derivatives. Absorbing cutoff and smooth-coefficient commutators on the larger collar gives the stated estimate. Iteration gives C∞ boundary regularity for smooth Dirichlet data and smooth forcing. The estimate requires no analyticity of the boundary.

The trace map H¹→H^(1/2) and a bounded right inverse can be seen in a half-space by extending tangential Fourier data with the factor exp(-t sqrt(1+|ξ|²)); its H¹ energy is equivalent to the H^(1/2) boundary norm. Flattening and a partition of unity yield the stated maps on every compact smooth wall. The normal trace of an H³ function is H^(3/2). Bounded smooth domains admit bounded H¹ extensions by reflection in boundary charts; Fourier truncation on a containing cube then proves compactness of H¹→L². These observations also justify compactness of a gain-of-one surface Sobolev embedding used below.

For smooth incident data, the exterior solution is smooth up to each complete original wall. Since its Dirichlet trace is zero, normal coordinates give U(s,t)=t∫_0^1∂_tU(s,λt)dλ on the fluid side. Its extension by zero to the material side is locally Lipschitz. Integration by parts against a compact smooth test function gives exactly

    (Δ+k²)W=(∂_ν U)δ_(∂D),

where ν points out of material. There is no derivative-of-delta term because the value trace is zero. If both value and normal traces vanish on a boundary patch, extension by zero across that patch is a weak homogeneous Helmholtz solution. The analytic continuation just proved then gives local Cauchy uniqueness. This also applies to an interior solution with zero Cauchy data and does not require an analytic wall.

### A2. Outgoing expansion, Rellich and exterior Dirichlet uniqueness

For an outgoing solution outside a containing sphere, exterior Green representation using Φ_k(x,y)=e^(ik|x-y|)/(4π|x-y|) is

    u(x)=∫_(Σ_R)[u(y)∂_(ν_y)Φ_k(x,y)-Φ_k(x,y)∂_νu(y)]ds_y,

where ν_y is the outward normal of the containing ball. This follows from Green's second identity on the region between Σ_R and a larger sphere and the outgoing condition; the far outer boundary terms cancel in the limit. Expanding the kernel on the fixed compact Σ_R gives, uniformly in θ and after radial differentiation,

    u(rθ)=e^(ikr)f(θ)/(4πr)+O(r^-2),
    ∂_ru(rθ)=ik e^(ikr)f(θ)/(4πr)+O(r^-2),

with f smooth in θ. The boundary integral and its differentiated kernels also show continuous dependence of f in every angular C^m norm on the fixed boundary Cauchy traces.

If an outgoing field has f=0, expand it on each outer sphere in the complete spherical harmonics Y_lm. Each radial coefficient solves the spherical Bessel ODE, and its outgoing condition leaves only a multiple of h_l^(1)(kr). The coefficient of e^(ikr)/r is the same nonzero constant multiple of that multiple, namely (-i)^(l+1)/k. Thus f=0 makes every outgoing coefficient zero. Completeness gives u=0 outside the sphere. Interior analytic continuation then gives u=0 on its connected true exterior. This is the needed Rellich argument.

For an outgoing homogeneous Dirichlet solution in G_D, Green's identity on B_R\closure(D) gives

    Im∫_(Σ_R)∂_ru conjugate(u)=0,

because the **whole** material boundary has zero trace. Passing to infinity using the preceding expansion yields

    k/(16π²)||f||²_L²(S²)=0.

Rellich and connected-exterior continuation give u=0. The proof neither deletes any material component nor imposes a radiation condition on a total field.

### A3. Existence, continuity and boundary smoothness of the exterior solution

Here is a standard combined-layer construction with its injectivity argument included. Write S_k and D_k for the single- and double-layer potentials built with Φ_k and the outward material normal. On a compact smooth surface their boundary traces satisfy

    γ_ext D_k=(1/2 I+K_k), γ_int D_k=(-1/2 I+K_k),
    γ_ext S_k=γ_int S_k=S_k,
    ∂_ν^ext S_k-∂_ν^int S_k=-I,
    ∂_ν^ext D_k=∂_ν^int D_k.

These jumps follow by isolating a flat tangent-plane patch: the leading normal kernel is the half-space Poisson kernel with total mass one-half on each side; the remaining curvature kernel is weakly singular and has the same trace from both sides. In local surface coordinates S_k and K_k have at worst an integrable 1/|x'-y'| singularity. The tangential Fourier transform of that leading kernel has order -1; localization and smooth remainders give bounded H^s→H^(s+1) maps. In particular K_k and S_k are compact on H^(1/2), and the potential with H^(1/2) combined density is H¹ on either side up to bounded collars, with the displayed traces. These are the layer estimates required in this construction; their local derivation is independent of any obstacle inverse theorem.

For prescribed Dirichlet f∈H^(1/2)(∂D), seek

    w=D_kψ-iS_kψ,
    (1/2 I+K_k-iS_k)ψ=f.

The boundary operator is Fredholm of index zero since it is one-half the identity plus a compact map. To prove injectivity, suppose its right side is zero. By A2 the exterior potential is zero. The jumps then give w_int=-ψ and ∂_νw_int=i w_int on the complete interior wall. The imaginary part of interior Green's identity is

    ∫_(∂D)|w_int|²=0.

Hence both interior Cauchy traces vanish. The zero-extension Cauchy argument of A1 gives w_int=0 in every material component, so ψ=0. Fredholm index zero proves existence and bounded inverse for every real k>0, without an interior Dirichlet eigenvalue exclusion. The resulting potential is outgoing and A2 gives uniqueness. The bounded inverse and layer bounds give continuity from H^(1/2)(∂D) to H¹ on fixed closed exterior collars and to the smooth far field.

If f is smooth, the equation ψ=2f-2(K_k-iS_k)ψ bootstraps ψ through all Sobolev orders, and the layer traces plus local elliptic estimates give smoothness of w up to the original wall. Since e^(ikx·ω) is smooth jointly in x and ω on compact x-sets, differentiating its parameter ω and using the same bounded solution map proves the smooth angular kernels used in the main proof. Smoothness and compactness of F_D then follow from the fixed-surface far-field representation in A2.

For Yukawa parameter i, existence and decay may instead be constructed variationally. Extend h∈H^(1/2)(∂D) to a compactly supported H¹ function near the wall and solve for the zero-trace correction using the coercive form ∫_(G_D)(|∇w|²+|w|²). The Hilbert-space Riesz representation theorem yields the unique H¹ exterior solution. Green's identity, justified first on large truncated domains and then by H¹ decay, gives

    -<Λ_(D,i)^ext h,h>=∫_(G_D)(|∇w|²+|w|²).

The bounded trace extension and the variational estimate prove the bounded DtN map and the energy identity used to define b_i. The boundary estimates in A1 apply equally to this parameter.

### A4. Physical unitarity with all constants

For g∈C∞(S²), choose polar coordinates about θ and let a_θ(t) be its azimuthal average at ω·θ=t. Its endpoint values are a_θ(1)=2πg(θ), a_θ(-1)=2πg(-θ). Integration by parts twice gives

    Hg(rθ)=(2π/(ikr))[e^(ikr)g(θ)-e^(-ikr)g(-θ)]+O(r^-2),

uniformly with radial derivatives. Combining this with the f-normalized scattered expansion yields outgoing and incoming total coefficients

    A=(-2πi/k)[I+ikF_D/(8π²)]g=(-2πi/k)S_Dg,
    B=(2πi/k)g(-θ).

The imaginary Green flux of the total physical solution is zero because its value trace vanishes on **every** physical wall. In the limiting outer flux, outgoing/outgoing and incoming/incoming terms contribute k(||A||²-||B||²); the two mixed oscillatory contributions have zero imaginary part (or cancel directly). Thus

    0=(4π²/k)(||S_Dg||²-||g||²).

Density extends this isometry to L²(S²). Because F_D is compact, S_D=I+icF_D is Fredholm of index zero. An isometry is injective; index zero makes it surjective, hence S_D is unitary. This proves both S_D*S_D=I and S_DS_D*=I with c=k/(8π²).

For distributional inputs, no norm conservation statement about ||δ_d|| is made. After cancelling the identity, both unitary equations are equalities of smooth-kernel operators. Equality on L² implies equality of their smooth kernels everywhere, so the operator identities extend to distributions by kernel pairing. Physical compact-region convergence for cap approximants follows from A3; this is the only passage to the original plane used above.

Finally, the polarized total-flux limit used in (R4) is obtained by the same outgoing/incoming expansion for U_2 and U_1. Their common incoming term gives ||g||² and their outgoing cross term gives <S_2g,S_1g>. Its coefficient 8π²i/k is twice the imaginary-flux coefficient, exactly as displayed in section2. This completes the physical foundations needed by the selected theorem.


## Final scope
The stated F–J conclusions follow by the complete paths above. The original full-class fixed-unit-plane alternative remains UNRESOLVED. No minimizing pair, convergent all-mode inverse, unrestricted geometry reduction, or epsilon=1 endpoint is claimed.


---
# Direct original-plane scope check

# Original-plane return test for all shrinking auxiliary nodal/correction families

AUTHOR_RESEARCH. Direct consequence of the complete fixed-chart response estimate and the nonzero reference plane discrepancy already carried in REQ1 E; no new fresh scope is claimed.

Let P=F_{B_a}[p_d]-F_{B_b}[p_d] in the exact reference geometry. P is nonzero: for all sufficiently high degrees the Bessel determinant j_l(ka)y_l(kb)-j_l(kb)y_l(ka) is strictly positive, and the actual plane coefficient is nonzero, so the two outgoing ball coefficients cannot agree in that degree. Thus c_*=||P||_2>0.

For the SAME fixed original coefficient-one plane, the complete outgoing solution operator in the fixed graph chart has the proven uniform estimate

    ||(F_{D_a(f_a)}[p_d]-F_{D_b(f_b)}[p_d])-P||_2 <= C delta(f).

This follows from the exact pullback inverse identity, with the complete nonhomogeneous outer forcing g_p=(partial_r-Lambda_out)p_d; it retains both physical obstacles and all modes. Hence every shrinking graph family considered here obeys

    ||F_{D_a(f_a)}[p_d]-F_{D_b(f_b)}[p_d]||_2 >= c_*/2

for sufficiently small delta. In fact its original-plane discrepancy converges to P. The eta^(3/2-o) or eta^(2-o) estimates refer to I_eta=(1-eta)I0+eta p_d and cannot be divided or relabeled as small pure-plane data. The exact linear relation is Delta[I_eta]=(1-eta)Delta[I0]+eta Delta[p_d]; neither Delta[I0] nor its actual geometry feedback vanishes on the changed walls.

This is an old continuity-neighborhood exclusion applied accurately, not a new global theorem or principal contribution. It is an executed physical return check: better auxiliary near-seed error does NOT make these geometries original-plane near-roots. Any proposed continuation to eta=1 needs newly proved full-response/geometry control after a finite departure; current local estimates do not provide it. No claim that all counterpairs must be nonperturbative follows.
