# Complete proof: physical full-wall perpendicular cost

This is a separate dependent physical cost test. It does not require acceptance of the current req1 or any cone-density theorem. The fixed outgoing foundation is reproduced in the appendix. Smoothness, separation and connected exteriors are the geometric assumptions in S2. All source fields and their incident coefficient are actual.

## 1. Full physical Banach-space response, not a formal derivative

Choose disjoint fixed tubular collars of every compact component of Σ and Γ. They can be disjoint because the old and target surfaces are separated. Extend ρν_D linearly from Σ into its collar, with a smooth cutoff, zero near Γ and outside a large enclosing sphere S_R. For small C^(2,α) norm, Ψ_ρ=id+V_ρ is an ambient C^(2,α) diffeomorphism. For smooth ρ it is smooth and gives the actual original-admissible D_ρ. Extend rν_B analogously in the disjoint Γ collar. The combined small ambient diffeomorphism preserves the topology and connected exteriors of every obstacle considered, and keeps A_ρ inside B_r and C_ρ separated from it. This is local geometry control, not a statement about long continuation.

On the fixed truncated fluid X_R=B_R\cl D, pull back the actual total solution using Ψ_ρ. Its weak form has the exact full outgoing DtN on S_R and the transformed coefficients

    A_ρ=det(DΨ_ρ)(DΨ_ρ)^(-1)(DΨ_ρ)^(-T),
    b_ρ=det(DΨ_ρ).

The inner Dirichlet trace is zero on all Σ; the outer load ∂r p_d-DtN(p_d) is unchanged, since Ψ is the identity there. In the operator norm H¹_Σ→(H¹_Σ)*, these coefficients, and hence the form, depend C² (indeed analytically near0) on ρ∈C^(2,α). The base operator is invertible by the full fixed outgoing argument in the appendix. A sufficiently small operator neighborhood has inverse given by the norm-convergent Neumann series. This proves C² dependence of the actual pulled-back field in H¹, with finite derivative bounds in that neighborhood, without assuming a uniform inverse over arbitrary moving obstacles.

The diffeomorphism is the identity in a fixed open collar of Γ. In that collar all parameter derivatives are actual Eulerian homogeneous Helmholtz solutions. Interior elliptic estimates on nested collars, applied also to parameter differences, upgrade the C² H¹ dependence to C² dependence in every fixed C^m norm on a smaller Γ collar. Evaluation at x+rν_B(x) is a C² operation into L²(Γ) on a small C^(2,α) target graph. Thus the full map ℱ is C² from Y into L² locally. Taylor's integral remainder gives

 ||ℱ(ρ,r)-ℱ(0,0)-Dℱ(0,0)[ρ,r]||_L²≤C||(ρ,r)||_Y².                (1.1)

All these estimates can first be proved for smooth graphs and extended by the fixed weak operator argument. The assertion about actual original obstacles is only for smooth graphs.

At fixed points in the old fluid the Eulerian first response w_ρ is homogeneous and outgoing, since p_d is fixed. Differentiating the WHOLE moved old-boundary equation gives

    w_ρ|Σ=-ρ a,  a=∂ν_Du on every A/C component.                    (1.2)

The complete outgoing Dirichlet representation is w_ρ(x)=∫Σ w_ρ(y)∂ν_yG_D(y,x)dS_y. Consequently w_ρ|Γ=Kρ with exactly S2's negative sign. Differentiating target evaluation adds r∂ν_Bu=rg, so Dℱ=Kρ+rg. The kernel of K is C∞ jointly on Γ×Σ: source/observation surfaces are separated, and the full Dirichlet Green solution is smooth to each fixed smooth old boundary. Its kernel includes old-component scattering feedback. The use of G_D is not omission of the signed source. In a free-kernel representation of w_ρ both its nonzero Dirichlet double-layer term and normal-layer term remain; (1.2) is solved by the complete background inverse.

## 2. Choose a genuine physical perpendicular direction

If g is not identically zero on Γ, choose a coordinate patch O whose compact subpatch has |g|≥g0>0. Let χ∈C_c∞(O;R) be nonzero and use coordinates y=(y1,y2) there. Put

 a_n(x)=χ(x)cos(n y1(x)),
 e_n(x)=i g(x)a_n(x)/|g(x)|,
 L_n(f)=∫_Γ a_n(x) Im[bar g(x)f(x)]/|g(x)| dS_x.                  (2.1)

The integrands are supported in O and extended by zero outside; no division through a zero of g is performed. The real functional kills rg for EVERY real r, pointwise. Also L_n(e_n)=∫a_n². By writing cos²=(1+cos(2ny1))/2 and integrating by parts inside the coordinate patch, this integral tends to (1/2)∫χ²>0. Thus L_n(e_n)≥c0 for large n. Cauchy–Schwarz gives ||L_n||_(L²→R)≤||χ||_L²=:C0 after increasing C0 if necessary. Derivatives of e_n through order s give ||e_n||_H^s≤C_s n^s for every fixed nonnegative integer s.

If g≡0 on Γ, pick any coordinate patch and take e_n=i a_n and L_n(f)=∫a_n Im f. All the same conclusions hold, now because target transport is identically zero. These two cases exhaust the fixed actual geometry. No claim about nonvanishing of a virtual-target normal derivative is required. If g has other critical or zero sets they have no effect on the selected patch.

We now impose the COMPLETE actual shell compatibility, rather than let the test fail a finite coordinate condition. Denote the targets just constructed by e_n^raw. Let P_N be the L² orthogonal projection onto the actual full finite-dimensional N(E) on Γ (zero if E=0), and replace e_n by (I-P_N)e_n^raw. Every fixed smooth coefficient of P_Ne_n^raw is an oscillatory integral on the compact coordinate patch; integration by parts gives O(n^(-N)) for every N. Since N(E) has a fixed smooth finite basis, the correction has this bound in every fixed C^m norm. It therefore preserves L_n(e_n)≥c0 after reducing c0, the uniform L_n norm and the H^s bound above.

For completeness these corrected data are traces of actual LOCAL Helmholtz solutions zero on A. Lift e_n smoothly to H_n in Ω with zero A trace. The equation Lv=-LH_n with homogeneous Dirichlet boundary is solvable exactly when -LH_n is orthogonal to the complete E. Green testing against each eigenfunction makes that condition precisely orthogonality of e_n to its outer normal trace. On E⊥ the fixed Dirichlet spectral inverse exists, since the remaining eigenvalues are separated from k², and elliptic regularity gives a smooth v. Then h_n=H_n+v has the claimed equation and whole traces. This is a local compatibility statement, not a physical outgoing plane realization. Only the BASE E is used to select these test inputs; when geometry moves the actual E and Q must still be recomputed.

## 3. Quantitative cross-wall adjoint suppression

Insert the full expression for K in L_n(Kρ). This is an integral over Σ against ρ(y) with kernel obtained by integrating in x∈O a smooth compactly supported coefficient times cos(n y1(x)). All coefficients include the actual a(y), G_D, g(x)/|g(x)| and surface Jacobians. Integrating by parts N times in the x-coordinate y1 has no boundary term because χ is compactly supported. Every fixed derivative of the joint kernel is bounded on the compact separated surfaces. It follows that

    |L_n(Kρ)|≤C_N n^(-N)||ρ||_L²(Σ)
              ≤C_N' n^(-N)||ρ||_(C^(2,α)(Σ)).                     (3.1)

The same proof after y differentiation supplies suppression in any fixed dual Sobolev norm, but the displayed norm is sufficient. Nothing is truncated in angular degree. Since L_n(rg)=0, equation(3.1) is valid for the FULL derivative, including arbitrarily large real target velocity.

If its complete L² error relative to e_n is at most c0/(2C0), then L_n(Kρ+rg)≥c0/2. Combine with (3.1) to obtain ||ρ||≥(c0/(2C_N'))n^N for every fixed N. This proves B. It is a physical map estimate, not a counterexample for an unrelated abstract compact operator.

## 4. Retain the nonlinear term and derive the exact cost alternative

Apply L_n to (1.1). Since its L² norm is bounded uniformly in n,

 |L_n(ℱ(ρ,r)-T)-L_n(Kρ+rg)|≤C1||(ρ,r)||_Y².                     (4.1)

If ℱ-T approximates εe_n to error at most c0ε/(2C0), then its L_n value is at least c0ε/2. Combining with (3.1) proves (*). If both nonnegative terms on its right were less than c0ε/4, the inequality would fail. Therefore either

 ||ρ||≥(c0/(4C_N'))ε n^N, or ||(ρ,r)||_Y≥sqrt(c0/(4C1))sqrt(ε).

This quadratic term is the FULL actual nonlinear remainder, including field feedback on all old components, target evaluation/curvature, and all cross interactions. It has not been set to zero or assigned a favorable sign. The estimate deliberately permits nonlinear square-root-sized motions; it does not establish their existence or rule them out.

Suppose, for contradiction, that for some finite integer s there were a uniform local right-correction estimate of the form in C. For integers n→∞ choose ε_n=n^(-L), where L>2s (and L>0). The targets f_n=ε_ne_n are smooth and ||f_n||_H^s≤C_s n^(s-L)→0. The hypothesized controls satisfy δ_n:=||(ρ_n,r_n)||_Y≤C C_s n^(s-L)→0, so are in the physical Taylor neighborhood. Exact equality is a special case of the approximate condition in(*). For any fixed N>s it gives, after division by ε_n,

    c0/2≤C_N'' n^(s-N)+C1' n^(2s-L)→0,

a contradiction. No differentiability or continuous selection of the alleged inverse was assumed: even existence with that uniform Lipschitz cost for every small smooth residual is impossible. This proves C.

## 5. Downstream implications and limitations

The old cone-density/packet mechanism allows finitely accurate local directions but provides no bounded full-wall inverse. The present theorem shows why a particular attempted repair—allowing all real old walls and the target to move and then assuming a uniformly Lipschitz finite-Sobolev-loss full residual inverse—still fails. Real target motion cancels only one real trace component at first order; separated physical responses must provide the oscillatory perpendicular component, with the exact cost above. A complete nonlinear attempt must either pay that cost or use a genuinely nonlinear scale/special residual structure.

This does not show that the actual residual -T has a forbidden high-frequency profile, or that a specific physical descent sequence must encounter these e_n. It does not imply that every nonlinear correction requires large motion, that an analytically weighted construction fails, or that isolated exact pairs are impossible. It is compatible with the newly proposed local complete-trace exact-M decrease and with old scalar local inverses. It supplies a precise mechanism obstruction and changes the next control question to a data-specific accumulated budget, not an unproved all-residual inverse.

When A or B moves, the true shell, complete E,N(E) and Q change; no frozen spectral projection is used anywhere in this proof. All actual physical solutions have the prescribed unit plane and outgoing scattered parts. No equality is propagated through an obstacle, no incoming field is removed, and no signed normal/double layer is erased. The original full-class uniqueness/counterpair alternative remains UNRESOLVED.


# EXACT DEPENDENCY APPENDIX: Full fixed outgoing form

Antecedent proof, not a new result or verdict premise. Old labels retain their original context; the new Banach-space and moving-target argument is supplied in full above.

# F. Complete outgoing and variational foundation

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





# EXACT DEPENDENCY APPENDIX: Complete physical exterior and rough-data argument

Antecedent proof, not a new result or verdict premise. Old labels retain their original context; the new Banach-space and moving-target argument is supplied in full above.

## 1. Direct exterior facts and rough dual fields

For a finite union of disjoint compact smooth boundary components Gamma with connected exterior, the outgoing Dirichlet problem is uniquely solvable for smooth traces and in the L2 boundary-solution sense. One construction uses the combined potential D^+mu-i eta S^+mu, eta real nonzero, and its exterior boundary operator A=I/2+K^+-i eta S^+. Here S has kernel Phi, D has kernel partial_nu_y Phi, and K is the principal-value boundary double layer. On a smooth two-dimensional surface S and K have order minus one; their off-component blocks are smooth. Thus A is Fredholm of index zero on L2 and on the standard Sobolev scale.

For completeness, injectivity has no interior eigenvalue exception. A density in its nullspace produces an outgoing exterior field with zero whole trace. Green's identity gives zero imaginary flux at infinity, hence zero far field and zero exterior field. The jump relations then give its interior field on each occupied component a homogeneous impedance boundary condition with nonzero purely imaginary coefficient. Its interior Green identity forces zero boundary value, and then zero Cauchy data imply zero interior field. The jumps give zero density. The Fredholm alternative yields the inverse. This proof works component by component on the bounded side and uses connectedness only for exterior uniqueness; it assumes no connected obstacle or boundary. If desired eta's sign can be reversed together with the potential convention; its nonzero imaginary impedance is the only point used.

The radiation and uniqueness assertions can be checked directly: outside an enclosing sphere the complete spherical-harmonic radial expansion has only outgoing spherical Hankel factors. The leading outgoing coefficient of each factor is nonzero, so zero far field forces all coefficients to vanish. Analytic unique continuation then gives zero in the connected fluid. Green's first identity yields the nonnegative infinity flux k||w^infinity||_L2(S2)^2. Constant-coefficient unique continuation follows, for example, by harmonic lifting e^(kt)w(x) into four dimensions and harmonic analyticity. No continuation through an obstacle is inferred.

The same combined-potential construction for L2 data gives an outgoing solution smooth in the open exterior. If the data vanish on Gamma_C and are merely L2 on the separated Gamma_B, the solution and its normal trace are smooth to C: in the boundary equation the B-to-C block is smoothing, and elliptic regularity for the order-zero diagonal equation gives smooth C density. This also follows from local Dirichlet regularity. The far-field kernel is smooth jointly in angle and boundary position. The cross maps between separated boundary components, including trace-to-normal maps, have smooth kernels. In particular the bilinear pairings below extend to every z in L2(Gamma_B) by smooth approximation. If v_z=0 in the fluid, its L2 Dirichlet trace gives z=0.

The incoming problem is defined by complex conjugating the outgoing one, with conjugated data. It has the same Sobolev mapping properties. These are boundary solutions, not extra physical incident fields.



# EXACT DEPENDENCY APPENDIX: Old complete physical shape responses

Antecedent proof, not a new result or verdict premise. Old labels retain their original context; the new Banach-space and moving-target argument is supplied in full above.

## 3. Smooth physical normal graphs and complete first/second response

For each fixed rho in C_c^infinity(Xi;R), extend rho nu to a smooth compactly supported vector field in a tubular neighborhood of C, zero near B. For small positive and negative t its normal graph is embedded and bounds an obstacle obtained by an ambient diffeomorphism. All original components/topology and the connected exteriors persist. The same construction fixes A too when section8 is used.

The actual solution and its pullback to a fixed collar are twice smoothly differentiable in t, and smoothly so on every fixed fluid compact set. One way to check this without a nonlinear inverse assumption is to pull the combined-field equation in section1 back to the fixed boundary. Its kernels are smooth in t as bounded operators on each smooth-boundary Sobolev scale. Every differentiated singular kernel contains displacement differences V(x)-V(y), which compensate its extra singular derivative; the surface Jacobian and normal derivatives are included. Taylor's formula with integral remainder gives the operator derivatives. The inverse is differentiable by A_t^-1-A_0^-1=-A_0^-1(A_t-A_0)A_t^-1, iterated once more. The pulled-back plane data are smooth. Potentials away from the moving boundary are differentiated directly. Local elliptic regularity for the pulled-back smooth-coefficient equation gives the smooth one-sided boundary derivatives. These observations establish the needed C2 dependence for each fixed smooth rho, not a uniform inverse over arbitrary moving geometries.

Differentiating U_t(x+t rho nu)=0, holding the base point and base normal fixed, gives the EULERIAN fields w=U'_0 and a=U''_0:

       w|B=0,                 w|C=-rho g,
       a|B=0,                 a|C=-2rho partial_nu w-rho^2 partial_nu^2 U.

Both w,a are homogeneous and outgoing because the prescribed incident plane is fixed. On the old C, U=0 and all tangential derivatives of its trace vanish. The normal-coordinate Laplacian is partial_nu^2+H partial_nu+Delta_Gamma at the boundary, so partial_nu^2 U=-H g. Therefore

       a|C=2rho Lambda_CC(rho g)+H rho^2 g.                   (3.1)

Lambda_CC is the FULL block with zero B data; it includes all interaction with B and all C components. In particular it is not a free-space or single-component approximate multiplier. B is fixed, so J1=partial_nuB w and J2=partial_nuB a without omitted normal-motion terms. A curve with a second normal acceleration eta would add -eta g on C, hence J1(eta); that addition vanishes when tested by a first-order annihilator.

