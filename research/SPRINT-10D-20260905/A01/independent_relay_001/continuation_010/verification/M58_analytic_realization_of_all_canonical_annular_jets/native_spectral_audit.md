# Independent spectral and jet-comparison audit

Run: `20260909T020023Z_09f6ad23641d`.

RH_MODE: `AUDIT_RH`.

Role and visibility: independent bounded audit of Sections 2--9 of the new annular realization proof. Only the submitted statement and proof packet are mathematical inputs. Earlier verdicts, exploratory proposals, and source status labels are not premises. Required model pair is inherited `gpt-6-astra` / `ultra`. No model helper, installation, Git/B/Goal action, or control-state change was used.

The parent verifier owns native memory, external-reference checks, certificate replay, final synthesis, and the final JSON. This file is a mathematical audit record, not that final JSON.

## Input hypotheses and dependency boundary

The assigned argument fixes k=1, the consecutive first two positive j_1 zeros a<b, and U_0=j_1(r)(theta_x+i theta_y). It retains the actual U_1,U_2,U_3 and f_R,g_R,h_R. In particular U_2,U_3 are total fields and have zero regular degree-one coefficient. At all subsequent orders the fixed recursion has zero outer graph coefficient, inner graph coefficient in the real five-dimensional space Q, zero total regular degree-one field coefficient, smooth Helmholtz fields on a neighborhood of the base closed shell, and all complete formal boundary identities.

Those structural seed/recursion properties are the inputs actually needed in Sections 2--9. Their derivation from the carrying packet is a separate root audit task. They are not inferred here from an author verdict or from finite truncation agreement.

The requested conclusion includes existence of a locally unique analytic graph correction beta=O(t^4), an exact complex Dirichlet eigenfield with independent real and imaginary parts, analytic material fields in all fixed smooth norms, physical Eulerian analyticity on each interior compact, and agreement of every canonical coefficient. It does not include globally entire incident/outgoing convergence or an original fixed-plane inverse-obstacle conclusion.

## Section 2: base spectrum and normalization

1. The finite expression for Q_l=r^2|h_l|^2 has constant term one and positive remaining coefficients. The quoted successive coefficient ratio agrees with the displayed factorial formula: A_(m+1)/A_m=(2m+1)[l(l+1)-m(m+1)]/[2(m+1)].
2. For l>=2, comparison with Q_1=1+r^(-2) is strict for every r>0. The degree-one r^(-2) coefficient is already larger, and all further coefficients are positive.
3. The phase derivative is Im(h_l'/h_l)=1/(r^2|h_l|^2)=1/Q_l, with the stated Wronskian sign. No positive real zero of h_l is possible because j_l,y_l cannot vanish simultaneously.
4. The continuous degree-one phase increment between consecutive zeros of j_1 is pi. Strict positivity of its derivative and absence of an intervening real-part zero exclude any larger odd multiple of pi.
5. Consequently every l>=2 phase increment is in (0,pi). The determinant j_l(a)y_l(b)-j_l(b)y_l(a) is the product of the two moduli and the sine of this increment, and is positive.
6. At l=0 the determinant equals sin(b-a)/(ab). The root equations give b-a=pi+atan(b)-atan(a), hence pi<b-a<3pi/2. The determinant is nonzero.
7. At l=1 both j_1 endpoint values vanish and y_1 does not vanish. The one-dimensional radial Dirichlet kernel is precisely j_1. Harmonic completeness then gives exactly the real three-dimensional space K_0 stated in the proof.
8. The angular integral of theta_i theta_j is (4pi/3)delta_ij. Thus H=(4pi/3)int j_1^2 r^2 dr gives the stated orthonormal basis phi_i, and U_0 has coordinate vector sqrt(H)(1,i,0).
9. The bounded smooth annulus has compact Dirichlet resolvent, so eigenvalue one is isolated with multiplicity three. This supports the fixed cluster contour used next.

No critical error or gap was found in this section.

## Section 3: analytic pullback, resolvent, and common smooth radius

1. The radial map keeps each direction theta fixed. Its radial derivative is 1+chi_a' d_a+chi_b' d_b, so sufficiently small parameters give positive derivative and positive radius. Its endpoint images are exactly the prescribed two graphs. This proves the global radial diffeomorphism assertion, including the closed boundaries.
2. The displacement is a finite polynomial in t plus a linear combination of fixed smooth q_j. In each fixed C^m norm, DT_z, its inverse, determinant J_z, and J_z^(+/-1/2) are analytic in the real parameter. A single small complex parameter neighborhood can be used: uniform nonvanishing of the determinant and a branch of the square root near 1 are controlled in a low spatial norm, while each further spatial derivative is a finite expression with the same nonvanishing denominators. Constants may depend on m.
3. Q_z is the correct unitary physical-to-reference L2 pullback for real parameters, since dx=J_z dy. The stated form is therefore that of the pulled-back positive Dirichlet Laplacian. Multiplication by J_z^(-1/2) preserves H_0^1.
4. At real parameters the form is self-adjoint. For complex parameters its coefficients are extended holomorphically from their real values, using bilinear transposes. The proof explicitly avoids conjugating the varying complex parameter. The complex coercive inverse follows by perturbing the base coercive form in operator norm H_0^1 -> H^(-1); it does not require positivity of a holomorphic matrix at nonreal parameters.
5. The inverse C_z=(A_z+1)^(-1) is analytic L2 -> L2, by the fixed form inverse and a local Neumann series. Compactness follows from the gain into H_0^1 and the compact inclusion into L2.
6. A fixed circle around 1/2 lies in the resolvent for a common small neighborhood by L2 norm continuity. Its Riesz projection has rank three; it is orthogonal and preserves real functions for real parameters.
7. Phi^*P_z Phi equals I at zero. Its convergent inverse-square-root series gives an analytic frame E_z. For real z, P_z^*=P_z=P_z^2 proves E_z^*E_z=I. This does not select individually analytic eigenvectors at a multiple eigenvalue.
8. The higher regularity argument is valid on a common parameter neighborhood. Choose first a neighborhood on which the H1 inverse, strong ellipticity (and the scalar Dirichlet complementing condition), and the L2 contour all hold. For every parameter in that neighborhood, elliptic Dirichlet regularity upgrades the same inverse to H^s -> H^(s+2) intersect H_0^1 for each nonnegative integer s. There is no compatibility condition on the H^s right-hand side for this single Dirichlet inverse.
9. At any fixed parameter in that same neighborhood, A_z+1 is an analytic bounded operator H^(s+2) intersect H_0^1 -> H^s and is bijective by the preceding regularity upgrade. The Banach inverse theorem supplies local operator analyticity there. These local analytic inverses agree with the unique L2 inverse, hence they establish analyticity on the original common neighborhood rather than requiring an intersection of infinitely many shrinking neighborhoods. This fills out the precise logic already indicated by the proof's regularity-upgrade sentence.
10. The contour identity P_z=C_z^m R_(m,z) is correct. On a spectral value c inside the contour, the integral of lambda^(-m)/(lambda-c) is c^(-m), so multiplication by c^m gives one; outside the contour it gives zero. Zero is outside the contour. Equivalently the identity follows directly from holomorphic functional calculus. The m-fold inverse gains 2m derivatives, whereas R_(m,z) is analytic and bounded on L2.
11. This proves analytic E_z into every fixed Sobolev and hence every fixed C^m space. Bounds on compact parameter subsets can depend on the spatial order. A compact parameter subset has a finite cover by the local analytic inverse neighborhoods for each chosen s, yielding the required finite bounds.
12. If M_z=E_z^*C_zE_z, cluster invariance gives C_zE_z=E_zM_z. Since M_z is invertible near M_0=(1/2)I, (A_z-1)E_z=E_z(M_z^(-1)-2I). Therefore the definition and symmetry of B_z are correct. Its physical columns satisfy the coupled cluster equation, exactly as the proof emphasizes.

No critical error or gap was found. In particular, the common C^m parameter radius is not an unsupported uniform-in-m estimate: the same complex neighborhood provides existence, while the norm bounds on it depend on m.

## Section 4: exact Cauchy gauge

1. The functional is fixed on a sphere inside the identity band. It is continuous on a C^1 neighborhood of that sphere, complex-linear, and real on real fields.
2. For j_1Y_j, the integrand reduces to (j_1 y_1'-j_1' y_1)Y_iY_j. Multiplication by the surface factor r_c^2 and the unit-sphere orthonormality gives +delta_ij. For y_1Y_j the two radial terms cancel. Different degrees integrate to zero.
3. Thus L extracts precisely the regular degree-one coefficient. There is no sign, normalization, or r_c^2 discrepancy.
4. At zero, phi_j=sqrt(4pi/3)j_1Y_j/sqrt(H), so G_0=sqrt(4pi/3)I/sqrt(H), which is invertible.
5. Since T_z is the identity on a neighborhood of the sphere, J_z is one there and the physical column and fixed frame column have identical Cauchy traces. G_z is therefore an analytic real matrix before imposing the constraints. The off-constraint columns need not solve scalar Helmholtz, and no flux argument is used to establish their G_z.
6. The alternative cofactor formula has the correct two transformed gradients and oriented surface vector. It directly proves analyticity for parameter-analytic spatially smooth reference maps: the fixed test field y_1(r)Y_i has a holomorphic extension to a sufficiently small complex neighborhood of a positive-radius compact collar.
7. After B_z c=0, the combined physical field and the irregular tests both satisfy scalar Helmholtz. Their flux vector has zero divergence. Homology or signed radial slabs then gives surface independence inside the actual annulus, including for intersecting radial surfaces.

No critical error or gap was found. A possible purely expository clarification is to retain the qualifier “parameter-analytic” when discussing “any smooth radial reference diffeomorphism” in the alternative formula; spatial smoothness alone is what is meant by “smooth” in the construction. An arbitrary nonanalytic parameter dependence would not give an analytic off-constraint G, but the proof does not use such maps.

## Section 5: seeded gauge and moving coefficient plane

1. A(t) is formed from the actual total U_n, rather than from their incident parts. With the stated seed input, its quadratic and cubic terms are zero. Its constant term is sqrt(4pi/3)(1,i,0).
2. Inverting G gives an analytic complex coefficient vector c(z) with c(0)=sqrt(H)(1,i,0).
3. The real and imaginary vectors remain independent by openness of rank two. Gram--Schmidt uses positive norms near the base and is real analytic in their real components. The oriented cross product completes it to O(z) in SO(3), with O(0)=I.
4. The first two frame directions span precisely the real plane generated by Re c and Im c, even though that plane depends on beta. No fixed-plane assumption is made here.

No critical error or gap was found.

## Section 6: five constraints and the analytic IFT

1. For a symmetric real 3x3 matrix in the O frame, zero entries 11,22,12,13,23 give exactly diag(0,0,b_3). This is equivalent to annihilating the first two coordinate directions and hence the independent real and imaginary coefficient vectors. Thus F=0 iff Bc=0. Five constraints suffice; there is no omitted sixth independent real condition.
2. Differentiating O^TBO at zero produces no O' terms because B_0=0.
3. For a physical column e_i, the coupled equation is (-Delta-1)e_i=sum_j e_j B_ji. Differentiating at zero gives (-Delta-1)w_i=sum_j phi_j B'_ji. The boundary derivative is w_i=-(V dot nu)partial_nu phi_i. These statements use only a finite material-to-Eulerian chain rule, supported by the smooth frame already established.
4. Green's identity against phi_k gives B'_ki=int_boundary w_i partial_nu phi_k=-int_boundary(V dot nu)partial_nu phi_i partial_nu phi_k. The inner normal is -theta, so positive inner radial displacement contributes with a positive sign.
5. On the inner sphere, partial_nu phi_i=-kappa_a theta_i/sqrt(H), and dS=a^2dOmega. Thus the multiplier is gamma=a^2kappa_a^2/H, exactly as stated.
6. The moment calculations give 4pi/3 in the constant column, +8pi/15 and -8pi/15 in the two diagonal q_2 entries, and 8pi/15 in each of the q_3,q_4,q_5 off-diagonal positions. The matrix is invertible, since its first 2x2 block has nonzero determinant and its remaining block is diagonal with nonzero diagonal.
7. The finite-dimensional real analytic IFT therefore yields a unique beta(t) near zero with beta(0)=0. The constructed field has exact complete Dirichlet traces and scalar Helmholtz equation because Bc=0. Gc=A is the exact Cauchy gauge.
8. Real and imaginary fields are independent because the physical frame is a real injective map on the coefficient space. This proves multiplicity at least two, and makes no assertion that the third eigenvalue has moved away from one.
9. The proof correctly postpones beta=O(t^4) to the coefficient comparison; it is not assumed when applying the IFT.

No critical error or gap was found.

## Section 7: difference-order uniqueness

1. V is a smooth Helmholtz field on the base closed annulus, with inner trace -kappa_a Psi h and outer trace zero, h in the real Q. Green's identity against the real phi_i gives the stated positive inner contribution (a^2kappa_a^2/sqrt(H))int Psi h theta_i. No complex conjugation is needed on phi_i because they are real.
2. The three integral equalities are equivalent to P_1(Psi h)=0.
3. The stated elementary projections all have the correct coefficients. In particular Psi q_3=(Psi^3-Psi bar(Psi)^2)/(2i), which projects to +(2i/5)bar(Psi); Psi q_5 projects to +(2i/5)theta_z. Thus the signs on the two imaginary basis directions are correct.
4. The projection for h=sum h_j q_j is h_1 Psi+(2/5)(h_2+i h_3)bar(Psi)+(2/5)(h_4+i h_5)theta_z. The three displayed complex functions form a complex basis of the degree-one space. Since all h_j are real, vanishing forces all five h_j to vanish.
5. V then belongs to the complexification of the previously proved three-dimensional Dirichlet kernel. Its expansion sum d_i j_1Y_i has L_i(V)=d_i. The zero gauge forces V=0.
6. The lemma asserts uniqueness only; it does not assume existence of a solution for arbitrary boundary data. The redundant sixth real Green equation is not mistaken for an additional shape parameter. No division by Psi is made at its zeros.

No critical error or gap was found.

## Section 8: complete canonical coefficient matching

1. Analytic material fields supply derivatives of any fixed finite order in every needed spatial norm. The inverse radial map is smooth in parameter and space, so its finite chain rule defines Eulerian coefficients on each compact interior set and smooth extensions of those coefficients to the base boundary.
2. There is no assumption of a common physical domain up to the base boundary for all t, and none is needed: the boundary coefficients are defined through the material chain rule. On every fixed open interior compact the physical field is defined for sufficiently small t, so differentiating its constant-coefficient PDE proves each Eulerian coefficient solves Helmholtz. Its smooth extension carries that equation up to the boundary.
3. The middle band is fixed, so coefficient extraction commutes with L. The field coefficient gauge agrees with the specified canonical gauge at each order, including zero gauge at all orders >=4.
4. The zero-order field is U_0 by the exact base frame and c_0. The zero-order graphs are a,b.
5. If every lower field and graph coefficient agrees, the new order-n terms in the moving zero trace are only Uhat_n(R)+kappa_R Psi rhohat_(R,n); all other Taylor terms use lower indices. This is true with coefficients rather than raw derivatives, so no missing factorial enters the subtraction.
6. At n=1,2,3 the outer coefficient agrees by the seeded graph formula and the inner difference is the n-th beta coefficient in Q. At n>=4 the two outer coefficients are zero and both inner coefficients lie in Q. Thus the difference-order lemma applies in every induction step.
7. The lemma forces both the inner shape difference and the entire field difference to vanish. At orders 1,2,3 this proves beta's first three coefficients vanish. At every later order it proves equality to the one previously fixed canonical recursive coefficient.
8. This is a finite argument at each order and does not infer convergence from finite-order solvability. The analytic family is constructed before the induction.

No critical error or gap was found.

## Section 9: physical convergence and uniqueness across cutoff choices

1. The weighted material field E_z c and its unweighted version J_z^(-1/2)E_z c are analytic in every fixed C^m norm on the common construction neighborhood. Substituting the analytic IFT curve preserves that property.
2. Section 8 identifies their Taylor coefficients with the formal material composition of the canonical fields and graph jet. Consequently these are convergent Taylor series in each fixed C^m norm; beta's ordinary finite-dimensional analytic series gives graph convergence.
3. On a fixed smaller closed annular band inside I, T_z is identically the identity. The material and physical fields coincide there. This gives one physical convergence radius valid for all fixed seminorms on that band, with different bounds permitted for different seminorms.
4. For any compact K strictly inside the base annulus, its radial extrema and the fixed sphere Sigma can be enclosed in a closed radial band strictly between a and b. New cutoffs can be placed in the two remaining collars and vanish on that whole band.
5. Repeating the spectral construction with these cutoffs uses the same boundary graphs and the same physical gauge. The new construction gives physical analyticity on K on a possibly K-dependent parameter interval.
6. The comparison between cutoff constructions is justified without assuming analytic parameter composition of arbitrary smooth fields. For real small parameters, the new solution is continuous and close to U_0 after the original pullback, and has small beta. This is enough to put it in the original local setting.
7. Every exact eigenvalue-one field for that graph pulls back to a C_z eigenvector with eigenvalue 1/2. It therefore lies in the original Riesz cluster. Its original frame coordinates are forced by the gauge to equal G_z^(-1)A(t).
8. Its coefficient vector satisfies B_z c=0 and hence the original five equations. The original local IFT uniqueness then forces the original beta(t), and invertibility of G forces the original physical field. Thus both cutoff constructions agree as real physical germs. This proves the claimed physical analyticity on K and convergence of the canonical Eulerian series there.
9. The same argument proves local uniqueness under the exact gauge and seeded graph formulas. It does not claim uniqueness without that gauge or on distant nonlinear branches.

No critical error or gap was found. The K-dependent radius is handled explicitly; no uniform radius up to the moving boundary in Eulerian coordinates, throughout all real space, or on all complex spatial compacts is inferred.

## Findings for parent synthesis

Critical errors within assigned Sections 2--9: none identified.

Gaps within assigned Sections 2--9: none identified.

The one optional wording clarification about a parameter-analytic reference map is not needed for the chosen fixed-band proof and is not a mathematical defect in its construction.

The result of this subaudit remains conditional only on the exact seed/recursion structural facts identified above being successfully reconstructed by the root audit from the carrying sources. No independent promotion of those facts, of the full submitted packet, or of the original fixed-plane problem is made here.

Reproducibility: this audit uses exact algebra, Green identities, finite-dimensional linear algebra, and the fixed-domain elliptic argument spelled out above. No numerical claim or executable computation is used by this subaudit.
