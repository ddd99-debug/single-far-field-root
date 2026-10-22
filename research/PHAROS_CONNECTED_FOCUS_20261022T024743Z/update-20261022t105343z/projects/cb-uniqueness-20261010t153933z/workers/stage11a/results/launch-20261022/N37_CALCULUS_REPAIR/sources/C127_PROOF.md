# Proof of the scoped response statement

All physical fields are used only in their own fluids. Complex observation points below refer to holomorphic extensions of explicit outgoing representations, not to another obstacle's physical field in solid. All operators are complete; there is no spherical or wall-mode truncation.

## 1. Fixed actual forward problem and a lawful common chart

Choose a smooth tubular collar of the whole compact Gamma and an enclosing sphere Sigma_R. With x=y+s nu(y), extend a scalar normal graph rho by

    Psi_rho(y+s nu(y))=y+[s+eta(s)rho(y)]nu(y),

where eta=1 near zero, is zero near the collar ends, and is fixed. Outside the collar use the identity. The extension is linear and bounded from C1(Gamma) to W1,infinity. If its derivative differs from the identity by less than a fixed number below one, it is a global orientation-preserving diffeomorphism; for smooth rho it is smooth. It is identity near Sigma_R. A small C2 ball also retains a positive tubular/reach margin at this fixed compact embedded surface. Supported graphs retain every other wall point. For a nested pair choose disjoint collars narrower than a fixed fraction of its positive gap.

Let O=B_R minus closure(D), and X0={u in H1(O):Tr_Gamma u=0}. The exact pulled total field solves A(rho)u=l_p, where

    A(rho)[u,v]=int_O C_rho grad u . grad bar(v)
       -k^2 int_O J_rho u bar(v)
       -<Lambda_R Tr_Sigma u,Tr_Sigma v>,
    J_rho=det DPsi_rho,
    C_rho=J_rho DPsi_rho^-1 DPsi_rho^-T,
    l_p(v)=<(partial_r-Lambda_R)p,Tr_Sigma v>.

Here Lambda_R is the FULL outgoing sphere DtN. The nonzero original-plane right side is fixed because the deformation is identity on a neighborhood of Sigma_R. Metric AND mass are retained. The inner homogeneous Dirichlet trace is exactly zero, so no missing inner surface forcing is replaced by a source model.

For completeness the fixed inverse acts on X0 to X0*. Compare A(0) with the coercive form int(|grad u|^2+|u|^2)-<Lambda_R,0 u,u>, where Lambda_R,0 is the exterior Laplace sphere map with multipliers -(ell+1)/R. The volume difference is compact by H1 to L2 compactness; Lambda_R-Lambda_R,0 is lower order than one and therefore compact H1/2 to H-1/2. These full sphere maps have the standard complete separated outgoing spherical-Hankel construction; no finite rows are removed. A(0) is Fredholm of index zero. A kernel element extends to an outgoing homogeneous exterior field with zero whole Gamma trace. The imaginary Green identity forces its complete far field to vanish. Rellich and continuation in connected G force the field to vanish. Thus A(0) is an isomorphism, with finite norm M.

The coefficient maps J_rho,C_rho are analytic in D(Psi_rho) in Linfinity on a small complexified C1 ball; transpose, not complex conjugate transpose, is used in this analytic extension. On REAL rho this is precisely the physical change of variables. There is a fixed constant C_A such that ||A(rho)-A(0)||<=C_A||rho||C1. In a ball of radius less than 1/(2M C_A), Neumann inversion is analytic and bounded by 2M. This is a fixed physical FORWARD inverse, not a real shape-control inverse or an inverse uniform over unrelated geometries. It supplies a third-order Taylor bound in the C1 graph norm for the pulled weak solution. All source changes are included in A(rho)^-1 l_p.

## 2. Complete observation norms

On the fixed sphere let f be the scattered Dirichlet trace. For zeta.zeta=1 its outgoing far field is

    F(zeta)=int_Sigma [ f partial_n exp(-ik zeta.x)
                           -exp(-ik zeta.x) Lambda_R f ].

The bilinear DtN pairing is interpreted in H1/2,H-1/2. The exponential and its derivatives form a bounded smooth family on compact K_sigma. The displayed map is therefore bounded from H1/2(Sigma) into Y_sigma. Together with the H1 trace theorem, section 1 gives an analytic shape-to-far-field map on the fixed C1 ball. In particular for fixed constants B_j,

    ||D F(0)rho|| <= B_1||rho||C1,
    ||D2 F(0)[rho1,rho2]|| <= B_2||rho1||C1||rho2||C1,
    ||F(rho)-F(0)-DF(0)rho-D2F(0)[rho,rho]/2||
          <= B_3||rho||C1^3.                         (2.1)

Norms here may be Y_sigma. They are all-mode bounds. The compact complex characteristic manifold contains neighborhoods of the real sphere; Cauchy inequalities also give each fixed real angular C^m bound, with constants depending on m and sigma.

For the fixed-B assertion choose a compact real collar K of Gamma_B strictly in G_A, with positive distance from closure(A). Choose a smaller smooth outward offset Gamma_A' of A inside B, and support the normal extension strictly inside Gamma_A'. Choose eta>0 so the real clearance of K from Gamma_A' exceeds 2eta, and put K_eta^C={x+i y:x in K, |y|<=eta}. The squared complex distance to every source point on Gamma_A' has positive real part. The principal square-root branch in exp(ik sqrt((z-y0).(z-y0)))/(4pi sqrt((z-y0).(z-y0))) is therefore holomorphic on a neighborhood of this compact set.

The fixed complete outgoing representation on Gamma_A', using its true DtN, bounds the holomorphic field on K_eta^C by its H1/2 trace on Gamma_A'. The graph extension is identity there, so that trace is bounded by the same pulled H1 solution. Define for an outgoing variation

    ||v||_X=||v^infinity||_Ysigma+sup_(K_eta^C)|v|.

Thus (2.1) holds in X too. Reducing the real collar slightly, Cauchy estimates control every real spatial derivative on Gamma_B. Its fixed smooth charts and normal then give both complete value and normal C^m seminorms. No inverse continuation estimate from a small far field is used. No analyticity of Gamma_B is required.

## 3. Exact real compensated boundary jets

On a fixed compact nonzero-q patch choose real a,phi as in the statement. Their existence with nonzero limiting r is proved in section 6. Put h=h_N and g=g_N. For the graph x -> x+(t h+t^2 g/2)nu(x), denote Eulerian first and second total-field derivatives by W,Z. Only these derivatives are outgoing. Differentiating the entire zero-wall trace gives

    W|Gamma=-h q,
    Z|Gamma=-2h partial_nu W-h^2 partial_nu^2 U-gq.

These identities follow from the exact fixed-domain change of variables, so no actual unknown field is evaluated on an inadmissible solid segment. The boundary PDE and zero whole trace give partial_nu^2 U=-Hq, while W=E_D[-hq] gives partial_nu W=-Lambda_D(hq). Hence

    Z|Gamma=2h Lambda_D(qh)+H h^2q-gq
           =2i h Im(bar(q)Lambda_D(qh))/bar(q).        (3.1)

The real g in the statement cancels ONLY the source-parallel part. It includes the complete outgoing imaginary DtN, not just its principal symbol. Since h has compact support inside the nonzero-q patch, g and (3.1) extend smoothly by zero; division elsewhere is unnecessary. Normal rotation and area factors are accounted for by the exact moved-wall trace and the pulled metric/mass; none is an independent incident load.

## 4. Complete fixed-geometry operator calculation

We use the standard smooth-surface classical pseudodifferential calculus, including elliptic parametrices, the principal commutator rule, and the localized noncritical oscillatory expansion stated below. Its applicability to the present complete exterior is as follows. Write Lambda=L+iK entrywise. Bilinear outgoing reciprocity makes L,K real symmetric operators. With Phi+=exp(ik|x-y|)/(4pi|x-y|), (Delta+k^2) Phi+=-delta, the complete exterior representation gives

    S+ Lambda+=-I/2+K0+.

The single-layer trace S+ has principal symbol 1/(2|xi|_Gamma); the smooth-surface double-layer trace K0+ is order -1. An elliptic PARAMETRIX, not an assumed genuine single-layer inverse, proves Lambda+ is classical order one with principal symbol -|xi|_Gamma. Internal Dirichlet resonances do not obstruct this parametrix. Repeating the identity for incoming Phi- and subtracting, both S+-S- and K0+-K0- are smoothing because sin(k|x-y|)/|x-y| and all the needed derivatives are smooth across the diagonal. Another parametrix yields Lambda+-Lambda- smoothing. Real coefficients give Lambda-=bar(Lambda+), so K is smoothing. Every lower-order term of the true exterior operator remains in these conclusions.

Write q=u+i v, with u,v real, and define on real functions

    C=M_u L M_v-M_v L M_u,
    R=M_u K M_u+M_v K M_v,
    A_q h=Im(bar(q)Lambda(qh))=(C+R)h.

Here C is skew-adjoint for real L2(dS), R smoothing. With Fourier convention D=-i partial, cancellation of the order-one terms gives the order-zero principal symbol

    c_0(x,xi)=i hat(xi).J,  J=u grad v-v grad u.

For every real smooth test b, exact transposition gives

    int b h C h=(1/2)int h [M_b,C]h.                   (4.1)

The commutator is order minus one with principal symbol

    -|xi|^-1 grad b . (I-hat(xi) tensor hat(xi))J.      (4.2)

All gradients, norms and area are for the actual induced metric. Lower symbols of C contribute only order minus two after this commutator, including surface-density corrections. One may equivalently use half-density coordinates.

Precisely the standard oscillatory rule used is: if P is classical of order minus one with principal p_-1, a is supported in a smooth coordinate patch and dphi never vanishes there, then

    P(a exp(plus/minus iNphi))
      =N^-1 exp(plus/minus iNphi)p_-1(x,plus/minus dphi)a
                  +O_L2(N^-2).

The remainder uses finitely many fixed symbol/amplitude/phase seminorms and is uniform for bounded test families. This follows by the usual local oscillatory kernel expansion around plus/minus N dphi; integration by parts treats the part off the diagonal. It is the classical smooth calculus, not an analytic-boundary or high-energy scattering approximation.

Apply this rule to (4.1). The symbol (4.2) is even in xi. Both signs of the REAL cosine are kept; the cross terms with phase 2Nphi are nonstationary and rapidly decreasing. The cosine average and transposition each contribute one-half. The smoothing R term also decreases faster than every power after testing. Thus

    N int b h_N A_q h_N
       =-(1/4)int grad b . [a^2|grad phi|^-1 P_perp J]+O_b(N^-1)
       =(1/4)int b r+O_b(N^-1).                        (4.3)

The same holds for complex b by linearity. This is a weak statement on the wall; high-frequency wall sidebands have not been declared absent.

## 5. Uniform all-output limit

The complete outgoing map T_D has a kernel P_infinity(zeta,y), smooth in y and holomorphic in zeta, uniformly bounded in every fixed y seminorm on K_sigma. For example use the mixed-reciprocity kernel given by the actual normal response to exp(-ik zeta.x); its compact-boundary data are holomorphic in zeta, the fixed forward inverse is bounded, and smooth boundary regularity gives the stated seminorms. These are mathematical test incidences, not extra physical loading of D_N.

Apply (4.3) to the uniformly smooth tests P_infinity(zeta,y)/bar(q(y)), cut off to a slightly larger nonzero-q patch. From (3.1) one obtains

    ||N Z_N^infinity-(i/2)T_D[r/bar(q)]||_Ysigma<=C/N. (5.1)

Direct repeated integration by parts against the same smooth kernel gives

    ||W_N^infinity||_Ysigma<=C_L N^-L for every fixed L. (5.2)

In the fixed-B version, the outgoing Poisson kernel at K_eta^C is also holomorphic in the observation and smooth in the wall variable, uniformly on that compact set. The same argument proves (5.1)–(5.2) in X with the corresponding complete outgoing fields. It directly pays all fixed-B Cauchy derivatives, not by continuation from the far field. These are estimates of complete kernels and include all angular and spatial tails.

## 6. Actual original-plane nonvanishing

The actual q cannot vanish on an open wall patch. Nor can it have a constant phase on a nonzero-q open patch. For either assertion, the relevant complex field or a constant-phase-rotated real component of U has zero value and normal Cauchy data on that patch. Its local zero extension across that smooth wall solves the constant-coefficient Helmholtz equation distributionally: both jumps vanish. Elliptic regularity/analytic continuation makes it zero in a neighborhood, then in the connected own exterior. In the constant-phase case this would make U real up to one constant phase. Both conclusions contradict U=exp(ik d.x)+O(1/|x|) along an unbounded sequence on the d ray. This argument uses an auxiliary Cauchy-zero extension, not a physical field through material.

It follows that there is a patch with q nonzero and J nonzero at some point. Choose dphi there not parallel to J and shrink the patch so dphi stays nonzero. The vector V0=|grad phi|^-1 P_perp J is nonzero at that point. Choose a real compact bump with a=1 there and directional derivative V0.grad a different from -div(V0)/2. Then r=div(a^2 V0) is not identically zero. The datum r/bar(q) is smooth, supported and nonzero. Its complete outgoing far field is nonzero by Rellich and own-exterior continuation. This proves the nonvanishing in the statement without a quantitative normal lower bound outside the chosen patch.

## 7. Polynomial remainder and source-based amplitude

For every fixed m, ||h_N||Cm<=C_m N^m. Fixed-domain boundary elliptic regularity gives Lambda:H^(m+3)->H^(m+2). Surface dimension two and Sobolev embedding H^(m+2)->Cm, together with Leibniz on each derivative and the supported division, give

    ||g_N||Cm<=C_m N^(m+3).

In particular ||h_N||C1<=CN and ||g_N||C1<=CN^4. Insert rho=t h_N+t^2 g_N/2 in (2.1). The exact terms through order two are t W_N+t^2 Z_N/2. The remaining terms, including both mixed Hessian terms, obey

    ||Rem(N,t)||<=C[|t|^3 N^5+|t|^4 N^8
                                  +( |t|N+|t|^2N^4 )^3]. (7.1)

If |t|N^3<=1 this is at most C' |t|^3N^5. Constants come from the SAME fixed physical inverse, chart and observation norm and do not depend on N,t. No actual source derivative or high-frequency normal factor is silently frozen.

For the far-field statement m_N=||W_N^infinity||Ysigma>0. For the fixed-B statement use m_N=||W_N||X>0 instead; a far-field-only amplitude does not control near-field observations. Positivity follows because qh_N is nonzero and the full outgoing map is injective. Equations (5.2) imply t_N=sqrt(Nm_N) tends to zero faster than every fixed inverse power. With epsilon_N=t_N^2/N=m_N,

    ||t_N W_N||/epsilon_N<=t_N ->0,
    ||Rem(N,t_N)||/epsilon_N<=C t_N N^6 ->0.

Using (5.1) and the Taylor factor one-half now proves the claimed limit with factor i/4. Further,

    ||rho_N||Cm<=C_m[t_N N^m+t_N^2 N^(m+3)] ->0

for EVERY fixed m. Thus all sufficiently large finite graphs are lawful smooth ambient images and preserve topology, entire boundaries and own exteriors. For the nested version their displacement is eventually less than half the old gap. No diagonal collapse is used. This is a sequence of small physical responses at the fixed base, not an iteration towards matching.

## 8. Exact single-wall range distinction and fixed-B identification

If the nonzero limit G_D equaled -T_D[q h] for a smooth REAL h, complete far-field uniqueness would give -qh=i r/(4bar(q)) on the whole wall. On the supported patch multiplication by bar(q) equates a real quantity to a nonzero purely imaginary quantity, impossible. This says nothing about the closure of the derivative image or the combined two-wall derivative.

For fixed B all real observation points are in G_A for large N. With f=U_A|B, the actual own-exterior relation is partial_nuB U_A=q_B+Lambda_B f. The X convergence therefore gives the complete actual expansion

    (U_A_N|B, partial_nuB U_A_N-q_B)
      =(f,Lambda_B f)+epsilon_N(V|B,partial_nuB V)+o(epsilon_N)

in every fixed C^m norm. B and its actual q_B are fixed because its material does not change. The limiting value trace cannot be zero: outgoing uniqueness on B would then annihilate V outside B and continuation in connected G_A would contradict its nonzero A trace. Both fields keep exactly the original p; only their difference and V are outgoing.

## 9. Limit of the conclusion

The generated r is a supported divergence from a nonnegative squared real amplitude. Its sign cannot be freely chosen by negating the oscillation. Pairing the two-wall directions with the actual residual reproduces a positive-cone condition; no span-surjectivity or target-alignment assertion appears in this theorem. For a moving B the actual pulled value U_A,N(X_B,N) has first derivative -Tr_B E_A(q_A h_A)+h_B(q_B+Lambda_B f). Thus the fixed-B assertion is not a same-scale moving-wall assertion. The present proof supplies no equality of the two complete far fields, protected matching neighborhood, cumulative continuation, or CB/SC terminal result.
