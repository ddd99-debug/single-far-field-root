# Complete proof of the fixed-shell, exact-mass endpoint test F1–F3

The original k,d and unit plane are never changed. The complete outgoing foundation F from phase039 is appended verbatim. Its all-mode sphere DtN, compact-perturbation formulation, outgoing uniqueness and regularity are used at their exact scope. The actual-space/complement method was used in old039/A; the changed geometry and all required arguments are supplied below. No old verdict or unproved resonance expansion is a premise.

## 1. The two fixed shells and their full spectra

Put ℓ=π/k, a=1/k, b=a+ℓ/2, h=a+ℓ. For a spherical annulus r₀<r<r₁, the complete spherical-harmonic expansion, after setting w(r)=r u_l(r), gives the radial energy

    ∫_(r₀)^(r₁) [|w'|²+l(l+1)|w|²/r²] dr,
    ||u_l||²_(radial volume)=∫|w|²dr.

Dirichlet endpoints give ∫|w'|²≥π²/(r₁-r₀)²∫|w|². Equality is the one-dimensional first sine. For l≥1 the additional term is strictly positive. Thus the full ground eigenvalue is π²/(r₁-r₀)², simple, radial, and strictly positive inside. On a<r<h it equals k², while on a<r<b and b<r<h it equals4k². No angular mode has been omitted. Compactness of the bounded-domain Dirichlet inverse gives a positive gap above the simple k² eigenvalue in the A cavity. In particular E(Ω)=0 and Q=I.

The normalized A-cavity eigenfunction, extended by zero, is

    φ=N sin(k(r-a))/r, N=sqrt(k)/(sqrt(2)π).

Indeed4πN²∫₀^(π/k)sin²(ks)ds=1. Its mass on Ω, the first half interval, is1/2. At r=b it equals N/b≠0. The extended φ belongs to H¹ on any enclosing ball because it has zero trace at a,h.

## 2. Actual geometry that fixes both A and B

Fix L>h and choose a smooth radial cutoff χ, equal0 on a neighborhood of [0,b], equal1 on a neighborhood of h, and equal0 near [L,∞). Set V(x)=ℓχ(r)x/r, with value0 near the origin, and Tσ(x)=x+σV(x). For sufficiently small |σ| this is a smooth global radial diffeomorphism: its radial derivative1+σℓχ'(r) stays positive, and its radial value stays positive away from the region where it is the identity. It fixes cl B and hence A, is the identity near S_L and every farther sphere, and sends S_h to S_(h+σℓ).

Let Ĉε be the displayed aperture, for0<ε<(L-h)/4. On its boundary the gradient of H=(r-h)(L-r)(1-x₃/r) is nonzero. Away from the two axes the angular gradient is nonzero. On the north axis H=0. On the south axis H=2(r-h)(L-r), whose only radial critical level is(L-h)²/2, greater than ε². Thus its compact positive level is smooth and one-sided, and lies strictly between h and L. The solid is connected: moving angularly toward the south increases H, and along the south axis moving toward the radial midpoint also increases H. Its fluid exterior is connected: at each radius its fluid directions are a north cap or the full sphere, joined to the open north radial passage; the inner and outer regions connect through that passage. The same holds with either fixed inner ball A or B inserted.

For |σ| small, h+σℓ>b with a uniform margin. Tσ preserves all these paths and fixes the inner balls. Rotations preserve them too. Thus every positive ε and such σ defines actual admissible A/B common-shield geometries, all inside B_L, with all old sphere walls unchanged. No limiting closed aperture is used as a physical geometry.

## 3. Exact outgoing forms and actual zero-extension spaces

Fix R>L and H¹(B_R). Let

    Vε={u∈H¹(B_R):u=0 a.e. on A∪Ĉε},
    V₀={u∈H¹(B_R):u=0 a.e. on A∪{h<r<L}}.

The latter is the direct sum of H₀¹({a<r<h}) and the outer H¹ region L<r<R with zero trace at L, both extended by zero. This follows from ordinary smooth-boundary trace/zero-extension facts. Every V₀ function is in every Vε. Any weak H¹ limit of a bounded u_n∈Vε_n, ε_n→0, lies in V₀, because every compact subset of the annulus off its north axis is eventually solid; that axis has zero volume. This is weak closure of the true H¹ spaces, not continuation of a physical field through a solid.

Put Jσ=det DTσ and Aσ=Jσ DTσ^{-1}DTσ^{-T}. The pulled-back actual outgoing sesquilinear form is

    aσ(u,t)=∫_(B_R)[Aσ∇u·∇bar t-k²Jσ u bar t]
                         -〈T_k γu,γt〉_(S_R).         (3.1)

The complete sphere operator T_k is as in the appended F. Set T₀,l=-(l+1)/R and

    qσ(u,t)=∫ Aσ∇u·∇bar t-〈T₀γu,γt〉.

On the whole fixed H¹ ball qσ is uniformly coercive for σ small; the gradient and positive sphere term control constants, and compactness proves the lower bound. The difference Kσ=aσ-qσ is compact H¹→(H¹)*: the volume embedding is compact and the whole T_k-T₀ tail is of order-1, as proved in F. The forms and compact operators depend smoothly in norm on σ. Their restriction to any closed subspace is Fredholm of index0. The bilinear form Bσ(u,t)=aσ(u,bar t) is symmetric, since Aσ is real symmetric and T_k is bilinearly symmetric in a real spherical-harmonic basis.

For incident p_e, e∈S², the exact load is f_e(t)=∫_(S_R)(∂r p_e-T_k p_e)γt. The pulled-back ACTUAL total field satisfies Bσ(U,t)=f_e(t) for all t∈Vε. Tσ is identity at S_R, so this is exactly the original scattering problem on the deformed geometry; the interior incident expression would be p_e∘Tσ, not an independently imposed plane in transformed coordinates. Full exterior uniqueness gives its inverse at every positive ε.

## 4. Uniform complement inverse and the corrected limiting Schur function

Define the complex-linear real functional λ(u)=∫_(a<r<h)φu, so λ(φ)=1, and Wε=Vε∩ker λ, W₀ similarly. These spaces are invariant under conjugation. At σ=0 the restriction of a₀ to W₀ is invertible. A homogeneous cavity vector in ker λ annihilates also the missing φ test by the eigenfunction equation, hence is a full k² eigenvector and zero by simplicity and λ=0. The exterior block is zero by the outgoing ball uniqueness. Index0 gives surjectivity.

The Wε inverse is uniformly bounded at σ=0 for all small ε. Otherwise normalized approximate-null vectors u_n∈Wε_n have a weak limit in W₀, annihilating all fixed W₀ tests because W₀⊂Wε_n. The limit is0. Testing the approximate equation against u_n, compactness of K₀ and coercivity of q₀ contradict norm1. Small norm perturbation in σ then gives a uniform complement inverse for |σ|≤σ₀, after choosing a fixed small σ₀. The same holds on W₀ and for the bilinear form.

Let wεσ=φ+vεσ, vεσ∈Wε, solve Bσ(wεσ,t)=0 for all t∈Wε, and set zεσ=Bσ(wεσ,φ). Then

    λ(wεσ)=1,
    Bσ(wεσ,t)=zεσ λ(t) for ALL t∈Vε.                 (4.1)

These fields have a retained cavity volume forcing; they are NOT homogeneous physical total fields. They are uniformly H¹ bounded. Define w₀σ and z₀σ by the same complement construction on V₀. The exterior part of w₀σ is0 by uniqueness; its cavity part is real because the cavity form and the constraint are real and its complement inverse is unique. Hence z₀σ is real and smooth in σ. At0, w₀₀=φ and z₀₀=0.

Unlike old039's whole-cavity scaling, w₀σ need not equal φ when σ≠0. The exact derivative is nevertheless computable. Differentiating z₀σ=Bσ(w₀σ,φ) at0, the term B₀(w'₀₀,φ) vanishes by the eigenfunction identity and λ(w'₀₀)=0. Thus

    z'₀(0)=∫_(a<r<h)[(div V)(|∇φ|²-k²φ²)
                                -2∇φ·DV∇φ]
            =-∫_(S_h) ℓ(∂rφ)²=-2k².                 (4.2)

To check the boundary formula, integrate the divergence of V(|∇φ|²-k²φ²)-2(V·∇φ)∇φ. Its difference from the displayed volume integrand is a multiple of Δφ+k²φ, hence0. On a Dirichlet wall ∇φ is normal, leaving -(V·ν)(∂νφ)². V=0 at A and V·ν=ℓ at h. Finally φ_r(h)=-Nk/h and4πℓN²k²=2k². This proves the derivative without importing a shape theorem or changing k.

Shrink σ₀ so z₀ has negative derivative throughout [-σ₀,σ₀], with its only zero at0. We have uniform convergence wεσ→w₀σ in H¹ and zεσ→z₀σ as ε→0 for this interval. Here are the actual-space details. From any ε_n→0, σ_n→σ, boundedness and weak membership give a limit in V₀ with λ=1, solving the W₀ complement equation. Its uniqueness gives w₀σ. Subtract w₀σ_n, which lies in V₀⊂Vε_n; the difference lies in Wε_n and tends weakly0. Testing its equation with its conjugate makes aσ_n of the difference tend0, because the fixed functional aσ_n(w₀σ_n,·) converges in norm. Compact K and coercive q imply strong convergence. A compact-parameter subsequence contradiction gives uniformity.

Continuity of zεσ in σ and the opposite limiting real signs at ±σ₀ yield a root σε^r of Re zεσ=0, with every such selected root tending0. No continuous root choice in ε is asserted.

## 5. Actual plane excitation at the root and suppression off the root

Let fεσ be the outgoing far field of the physical-coordinate wεσ extended outside S_R. Its boundary trace tends to0 uniformly in σ, so fεσ→0 in every C^m norm, by F. Equation(4.1) and λ(bar w)=1 give

    zεσ=Bσ(w,bar w)=aσ(w,w),
    Im zεσ=-k||fεσ||².                                (5.1)

Only the complete outgoing sphere flux contributes to the imaginary part; the real volume coefficients contribute none. At a real root z cannot be0, since(4.1) would make w a homogeneous outgoing whole-Dirichlet solution on a connected ACTUAL exterior, contradicting λ(w)=1. Thus at that root z=-ik||f||²≠0.

Let qεσ,e∈Wε solve Bσ(q,t)=f_e(t) on Wε. This q is a complementary response with a possible cavity source, not an independently prescribed physical field. The complement inverse bounds it uniformly in ε,σ,e. The actual homogeneous total solution is

    Uεσ,e=αεσ,e wεσ+qεσ,e,
    αεσ,e=4π fεσ(-e)/zεσ.                              (5.2)

Indeed its complement equation is exact; testing the full physical equation against w and using bilinear symmetry gives αz=f_e(w). On S_R, w is homogeneous outgoing outside, so f_e(w)=∫_(S_R)(w∂r p_e-p_e∂r w)=4πf(-e), by the full outgoing Green representation. The retained interior volume forcing of w does not alter this exterior identity. No arbitrary cavity load is substituted for the actual plane.

The complementary qεσ,e converges strongly in H¹, uniformly for |σ|≤σ₀ and e∈S², to q₀,e: zero for r<L, the actual total ball field U_(B_L;e) outside. On V₀ the cavity complement is invertible and has zero load, hence zero; the exterior block has exactly that plane load. To prove convergence, take subsequences σ_n→σ,e_n→e, pass to the weak limit using W₀ tests, then subtract q₀,e_n∈W₀⊂Wε_n and test with the difference. Load convergence, compact K and coercive q give strong convergence as in section4. This includes the original outer-plane forcing and justifies uniformity in e.

At σε^r choose eε maximizing |fε,σε^r(-e)|. Its value is at least ||f||/sqrt(4π), so

    |αε,σε^r,eε|≥2sqrt(π)/(k||f||)→∞.                (5.3)

Since σε^r→0, w restricted to the FIXED Ω tends to φ and q there tends0. Tσ is identity on Ω. Thus the actual Ω mass at this root tends∞. Conversely, at any fixed sufficiently small positive σbar≤σ₀, zε,σbar stays bounded away from0, fε,σbar→0 and q|Ω→0, so the actual Ω mass tends0 uniformly in e. The same suppression is uniform on compact σ sets not containing0.

## 6. EXACT prescribed actual mass on the FIXED shell

For each sufficiently small ε keep the direction eε from section5 fixed while varying σ in [σε^r,σbar]. For this fixed positive ε, the full actual exterior problem is uniquely invertible at every σ in the interval, and its smooth pulled-back operator and fixed load give continuous physical fields and hence continuous mass. Alternatively (5.2) gives the same continuity because zεσ is never0: if zεσ=0, (4.1) and uniqueness again contradict λ(w)=1. The mass exceeds M₀ at the first endpoint and is below M₀ at the second. The intermediate value theorem supplies a σε in this interval with

    ∫Ω|Uε,σε,eε|²=M₀ EXACTLY.                          (6.1)

Every such selection tends0: otherwise a subsequence has a nonzero limiting σ, where uniform off-root suppression forces mass0, contradicting M₀>0. No derivative of the mass or unique parameter selection is needed. Write αε=αε,σε,eε. On Ω, w→φ with norm1/sqrt2 and q→0, so the triangle inequality in(6.1) bounds |αε| and then gives

    |αε|→sqrt(2M₀).                                    (6.2)

Thus(5.2) yields Uε,σε,eε-αεφ-q₀,eε→0 strongly in H¹(B_R) in reference coordinates. Because Tσε→id smoothly and uniformly and fixes Ω, this is the same convergence in physical coordinates. More explicitly, composition by Tσε and its inverse is uniformly bounded on H¹; compose the small error, use strong continuity of composition on the fixed φ and on the compact family {q₀,e:e∈S²}, and obtain the asserted convergence without assuming uniform derivatives of moving shield charts.

Choose a rotation Oε with Oε eε=d. Under y=Oε x, p_d(y)=p_eε(x), so rotating the entire shield and field gives the SAME original unit plane. A,B,φ and Ω are rotation invariant, and the ball field q₀,eε rotates exactly to q₀,d. Rotations are H¹ isometries on centered balls. Therefore the physical zero-extended A fields satisfy

    Uε^A-αεφ-U_*→0 strongly in H¹(B_R).

The same holds on any larger fixed B_T by the outgoing sphere solution operator or by repeating the fixed-R argument. This proves F1 and the A part of F2 with no incident normalization.

## 7. The separate B response and the full wall/data comparison

The B problem uses its own spaces Vε^B, zero on B∪Ĉε, with limiting cavity b<r<h. At σ=0 this cavity has ground eigenvalue4k², so the limiting form is invertible on its full space, including the exterior ball block. The normalized approximate-null argument of section4, now with no mode removed, gives a uniformly bounded inverse on Vε^B at0; small norm perturbation gives one for |σ|≤σ₀ after reducing σ₀ if needed. The only limiting solution for the plane load is zero in the cavity and q₀,e outside. Weak closure, membership of the limit in each Vε^B, compact K and coercivity prove strong H¹ convergence uniformly for e and σ→0. Since Tσ fixes B and tends to identity, rotation to fixed d gives

    Uε^B→U_* strongly in H¹(B_T).

A fixed fluid collar of B is separated from all shields. Boundary regularity for the homogeneous B Dirichlet condition upgrades the B-field convergence there to all Sobolev orders and hence ∂ν_B Uε^B→0 in every C^m norm. In particular J→0. A fixed annular neighborhood of B for the A field lies strictly inside a<r<h and away from A/C; interior regularity applied to Uε^A-αεφ upgrades its H¹ convergence to whole B trace convergence. Thus

    ∫∂B|Uε^A|²→lim |αε|²·4πN²=(4k/π)M₀>0.

The complete outgoing scattered far fields converge in every C^m to that of B_L: for A the difference is the far field of the bounded αε times w, which tends0, plus the convergent complementary outgoing part; for B it follows from the strong trace convergence on an outer fixed sphere. These are full data, not selected directions.

For any finite allowed common C, if J(C)=0 then U_B has both its total value and normal derivative zero on the WHOLE sphere B. Zero extension through B is then a weak homogeneous Helmholtz field near that sphere (both possible surface terms vanish); local regularity and unique continuation make it zero in the connected exterior, contrary to its unit incoming amplitude. Hence J(C)>0 for every C. If A∪C and B∪C had equal complete far fields, Rellich would identify their actual fields on G_(B∪C); U_A would be zero on B and A, so its shell restriction lies in E={0}. Unique continuation would again contradict its unit plane. Thus no finite member is an exact pair. This is an old spectral/Cauchy obstruction used as an endpoint check, not a new full-class uniqueness assertion.

## 8. Surviving sources, geometry, and the actual inverse failure

The aperture closures tend in Hausdorff distance to {h≤r≤L}: every compact off-axis part is eventually solid, this subset is dense in the closed annulus, and compactness upgrades density to Hausdorff convergence. The radial diffeomorphisms tend uniformly to identity. Rotations do not affect the limiting annulus or the Hausdorff error. This annulus separates a bounded fluid cavity from infinity, so its exterior and the limiting full exteriors are disconnected. Filling the bounded cavities gives the same B_L. Every positive ε remained admissible; the limiting object does not.

For the zero-extended actual total fields, all Dirichlet walls give the distributional identity L_k u=Σ_all walls(∂νu)δ_wall. Strong H¹ convergence implies strong H^{-1} convergence of L_k on fixed balls. The fixed cavity mode satisfies

    L_kφ=φ_r(a)δ_(S_a)-φ_r(h)δ_(S_h).

These are the genuine jumps of its normal derivative across its zero-extension interfaces; there is NO layer on S_b, where the mode has nonzero value and is smooth. The exterior-ball part supplies T_* at S_L. Applying L_k to the convergences in sections6–7 proves F3's source claims. In particular along a convergent phase subsequence the A cavity contribution has nonzero amplitude sqrt(2M₀). Neither mass nor the associated signed source disappears.

Finally (4.1) supplies an explicit approximate null direction for the FULL A variational operator at the selected physical parameters. Its H¹ norm is bounded below by1/||λ||, its full dual residual is at most |zεσε| ||λ||, and zεσε→z₀(0)=0, while it is never0. Therefore the inverse norms diverge. Uniform boundedness of Tσε and its inverse transfers this assertion to equivalent physical energy norms. The selected actual plane responses nevertheless stay H¹ bounded by section6. Thus a bound on those particular physical fields is not a uniform resolvent bound, and small J with fixed mass and bounded fields does not control the actual second-wall trace in this family.

## 9. Scope and relation to the current control theorem

This example is an executed endpoint countertest, not a restriction imposed on original uniqueness. It yields exact-M zero infimum for ONE fixed design where exact zeros are already excluded, and demonstrates the remaining geometry/resolvent obstruction in actual original-plane fields. It neither supplies a monotone descent path nor contradicts the local exact-M control theorem. Its common shields are not obtained by assuming a path from an isolated pair. A finite local correction and a selected noncompact minimizing family are distinct statements.

The old039 derivation was read in full: it used scaling throughout the cavity, w₀σ=φ and a polynomial z₀(σ), followed by divergent amplitude selection. Those equalities are NOT used here. Sections2,4 and6 replace them with a fixed-A/B deformation, the corrected limiting complement w₀σ, its proved derivative-2k², and exact finite-mass selection. Classical simple resonance, compact-form theory and the original plane evaluation remain antecedents. The appended F contains the entire required outgoing foundation. No numerical certificate, uninspected paper theorem or old verdict is a premise. Original alternative UNRESOLVED; original formalization NOT_COVERED.


---
# EXACT OLD OUTGOING FOUNDATION: phase039/F.md

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.


