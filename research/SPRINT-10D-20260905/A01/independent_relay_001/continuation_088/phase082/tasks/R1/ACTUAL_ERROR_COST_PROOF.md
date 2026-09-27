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
