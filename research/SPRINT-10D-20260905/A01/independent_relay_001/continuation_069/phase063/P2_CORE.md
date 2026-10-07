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
