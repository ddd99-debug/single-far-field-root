# Proof of the whole axial connection theorem

The verified predecessors are f8b1ea68664329c2, edce6d1507222d53 and 8648267cb5989c98. We use the first for the physical source/force identities, smooth own fields, equality on E and the precise conditional lower budget. The second is the original source identity and regularity proof behind those uses; the third supplies the full collar geometry and smooth local multiplier. The whole hypotheses of those uses are in the statement. No Stage07 main manuscript or C1 draft is a mathematical premise. The proof below independently reconstructs the cylinder identity and every limit. No external theorem is imported without proof.

1. Complete current and source decay.

For a Helmholtz field u set T(u)=2Re(grad u tensor grad bar u)-(|grad u|^2-k^2|u|^2)Id. Differentiation of the Helmholtz equation gives div T=0. For real X,a differentiation then gives
 div[T(u)X+a Re(bar u grad u)-|u|^2 grad a/2]
 =grad bar u [2sym DX+(a-div X)Id] grad u
                  +[k^2(div X-a)-Delta a/2]|u|^2.
Indeed the two grad a.Re(bar u grad u) terms cancel; differentiating T yields the Helmholtz equation and its conjugate. On a complete zero wall grad U_j=q_j nu_j, so the current's material-normal flux is (X.nu_j)|q_j|^2. These calculations use the full physical gradient.

Since V is independent of t, transverse, and divergence free, div(chi(t/T)V)=0. Differentiating X_T therefore proves exactly M_T,W_C. For large T, chi=1 throughout the supports of C,a and throughout both complete materials and closure(Omega). Hence the multiplier equals V_loc,a_loc there where eta=1, and the wall term printed in N_j(T) is exact. Its perturbation of (d,0) is compact for each T. On { |t|<=T } its coefficients equal M_infty,W_C; outside this core C,a vanish. All their derivatives vanish there too.

The source representation and force identity from f8b1ea68664329c2 give
 s_j=-S_jq_j, integral_Gamma_j(d.nu_j)|q_j|^2=-Fwd.
The densities are smooth on their compact original walls, by the cited facts. On any fixed bounded transverse set and for |t| large, put R_z=|td+y-z| in its kernel. Then R_z is comparable to |t|, partial_t R_z is bounded, and |grad_y R_z|<=C/|t| uniformly in z. Differentiating exp(ikR_z)/R_z proves
 |s_j|+|partial_t s_j|<=C/|t|, |grad_y s_j|<=C/|t|^2.
All constants are for the fixed actual source and transverse support. These estimates prove convergence of every infinite-cylinder transverse energy. Smoothness proves finiteness on compact sets.

2. The full solenoidal cylinder identity, including the original source.

Choose a transverse disk containing supp V and the transverse projections of both closed materials strictly in its interior. Take the own exterior truncated by that disk times [-L,L], with L larger than the absolute t-coordinates of both closed materials. The lateral current T(U_j)V vanishes. Its divergence is 2 S:Re(grad_y s_j tensor grad_y bar s_j), since div V=0 and grad_y p=0. Its axial cap flux is
 2Re[(partial_t U_j) conjugate(V.grad_y U_j)]
with sign +/- on the two caps; V.d=0 removes the scalar tensor term. Its integral is O(L^-2), using the preceding derivative estimates and bounded transverse area. The inner wall normal for fluid is -nu_j. The divergence theorem therefore gives, on letting L tend to infinity,
 2 integral_Gj S:Re(grad_y s_j tensor grad_y bar s_j)
                  =-integral_Gamma_j(V.nu_j)|q_j|^2.   (A)
There are no omitted cap or hidden-fluid terms. The integrable bound |grad_y s_j|^2=O(|t|^-4) justifies the limiting volume integral.

Since S has trace zero on its two-dimensional plane, (2S)_-=r_V Id_perp-S. Thus (A) gives
 integral_Gj grad_y bar s_j (2S)_- grad_y s_j
 =integral_Gj r_V|grad_y s_j|^2
                      +(1/2)integral_Gamma_j(V.nu_j)|q_j|^2.
Add the complete wall cost (-(d+V).nu_j)_+|q_j|^2 and use (-b)_+=(|b|-b)/2. The V wall moment cancels and the remaining signed translation moment is
 -(1/2)integral_Gamma_j(d.nu_j)|q_j|^2=Fwd/2.
Splitting the volume into E and O_j uses the accepted decomposition up to the null original walls; in O_j, grad_y U_j=grad_y s_j. This proves the baseline finite budget Fwd/2+E_V+Y_V,j+A_d+V,j/2.

Now remove precisely G_j intersect closure(Omega), add Q_C and (W_C)_- on the remaining volume, and change the whole wall from d+V to d+V+C. These are exactly the three terms defining K_j. Q_C and W_C are compactly supported, since M_C and W_C are; all their volume integrals are finite even if the arbitrary boundary of Omega has positive volume. This proves (iii), including its convex combination, with every original density and field retained.

3. Finite-dimensional spectral calculation with the degeneracy set.

Let a_0>0 and consider the real symmetric 3 by 3 matrix
 A_b=[[a_0,0,b_+],[0,-a_0,b_-],[b_+,b_-,0]],
 with longitudinal unit vector e_0=(0,0,1). Since e_0.A_b.e_0=0, spectral diagonalization gives
 e_0.(A_b)_-.e_0=(1/2)e_0.|A_b|.e_0<=|b|/2.    (B)
The inequality follows from scalar Cauchy--Schwarz on the squared projections of e_0 on an orthonormal eigenbasis, since e_0.A_b^2.e_0=|b|^2. A real symmetric matrix has such a basis: maximize its quadratic form on the unit sphere, use the Lagrange equation for an eigenvector, and repeat on its invariant orthogonal complement.

For completeness, ordered eigenvalues shift by at most the norm of the perturbation. To see this, an ordered eigenvalue equals the minimum over subspaces of the appropriate dimension of the maximum Rayleigh quotient; the equality follows by intersection with the span of the upper eigenvectors and by choosing the span of the lower eigenvectors. Adding a matrix of norm h changes every Rayleigh quotient by at most h and proves the claim. The perturbation from diag(a_0,-a_0,0) has norm |b|.

If |b|<a_0/2, the outer eigenvalues have magnitude at least a_0/2 and at most 3a_0/2, whereas the central eigenvalue lambda_0 has magnitude at most |b|. For any normalized outer eigenvector (u,z), lambda z=b.u, hence |z|<=2|b|/a_0. Their combined contribution to e_0.|A_b|.e_0 is at most 12|b|^2/a_0. The central eigenvalue satisfies the exact Schur equation
 lambda_0=-b^T(diag(a_0,-a_0)-lambda_0 Id)^(-1)b,
 so |lambda_0|<=2|b|^2/a_0.
The inverse exists because |lambda_0|<a_0/2. A central eigenvector cannot have z=0, since then its eigenvalue would be +/-a_0. Consequently
 e_0.(A_b)_-.e_0<=7|b|^2/a_0
in this range. When |b|>=a_0/2, (B) is at most |b|^2/a_0. The uniform bound with constant 12 therefore holds for all b.

As b tends to zero along a fixed direction, the negative outer eigenvector has transverse component tending to (0,1) up to sign, and longitudinal component -b_-/a_0+O(|b|^2/a_0^2). More explicitly, choose its sign so that the second transverse coordinate tends to 1. The first equation (a_0-lambda_-)u_+=-b_+z and lambda_-z=b.u, together with |lambda_-+a_0|<=|b| and |z|<=2|b|/a_0, give u_+=O(|b|^2/a_0^2), u_-=1+O(|b|^2/a_0^2), and z=-b_-/a_0+O(|b|^2/a_0^2). Its negative spectral contribution is b_-^2/a_0+o(|b|^2). The central normalized eigenvector has squared longitudinal component 1+O(|b|^2/a_0^2), and its Schur equation yields
 lambda_0=-(b_+^2-b_-^2)/a_0+O(|b|^4/a_0^3).
The positive outer eigenvalue contributes zero to the negative part. Hence
 e_0.(A_b)_-.e_0=max(b_+^2,b_-^2)/a_0+o(|b|^2).  (C)
This includes equal squared components, for which the central contribution is of higher order.

On the axial ends T<|t|<2T put tau=t/T. Here the full matrix is
 A_T=[[2chi(tau)S,chi'(tau)V/T],[chi'(tau)V^T/T,0]],
 and W_C=0. If r_V>0 and chi>0, apply this calculation with a_0=2chi r_V and b=chi' V/T. If chi=0, its derivative is zero because chi is smooth nonnegative. If r_V=0, the transverse block is zero and direct eigenvalues 0,+/-|chi' V|/T give
 d.(A_T)_-.d=|chi' V|/(2T).
At every point, (B) gives T d.(A_T)_-.d<=|chi'||V|/2. For r_V>0 it tends to zero; for r_V=0 it equals that majorant. Integrating with dt=T d tau therefore gives the axial plane fee
 (k^2/2)TV(chi) integral_{r_V=0}|V|.
The majorant is integrable on the fixed compact (tau,y) set.

Here and in the next limit one can justify integration directly by exhaustion. On sets where r_V and chi are bounded below, the displayed expansions are uniform because all remaining coefficients are bounded. Restrict first to such sets; then the integral converges uniformly there. On their complements, bound by the printed integrable majorant. Those majorant integrals tend to zero after excluding the exactly computed zero sets, by countable additivity of the finite measure whose density is that majorant. This proves each limit without a uniform transverse spectral gap. For the quantitative limit a majorant is a fixed numerical multiple of chi'^2|V|^2/(chi r_V), which is integrable under exactly (iv). This exhaustion argument also covers points where chi'=0.

4. Actual fields, complete limit and quantitative coefficient.

On the ends write grad U_j=ikdp+e_j. The source estimates give |e_j|<=C/T there; ||(A_T)_-|| is bounded and the end volume is O(T). The integrated negative quadratic in e_j is consequently O(T^-1). The plane energy is uniformly bounded by (B). The absolute integrated mixed term is at most twice the square root of the product of those two nonnegative energies: diagonalize the positive matrix pointwise to apply vector Cauchy--Schwarz and then apply integral Cauchy--Schwarz. Thus the mixed term tends to zero. This proves the axial fee for the actual field.

The omitted infinite-cylinder tail has energy O(T^-3), because its matrix is (2S)_-, which is transverse, and grad_y s_j=O(|t|^-2). For large T the core and both full walls are unchanged, and outside |t|<2T the legal coefficients vanish. Adding the exact core and wall terms proves (ii). Since TV(chi)>=2 and k>0, its fee vanishes exactly under the stated almost-everywhere condition.

Under (iv), (C) gives pointwise
 T^2 d.(A_T)_-.d -> chi'^2 max(|V_+|^2,|V_-|^2)/(2chi r_V)
on r_V>0,chi>0. The uniform quadratic bound from section 3 supplies the integrable majorant. The exhaustion argument there proves that the integrated plane energy is K_end/T+o(T^-1).

For the sharper actual error, split e_j=e_{j,t}d+e_{j,y}, with |e_{j,t}|<=C/T and |e_{j,y}|<=C/T^2. For a positive matrix B,
 e_j^*B e_j<=2|e_{j,t}|^2 d.B.d+2 e_{j,y}^*B e_{j,y}.
The integrated first term is O(T^-3) by the plane bound O(T^-1), and the second is O(T^-3) by bounded norm and volume O(T). The mixed term with the incident gradient is then O(T^-2). The removed tail is O(T^-3) as before. Thus the full budget, not only its plane part, has the expansion in (iv).

For the explicit swirl, f is a smooth function of rho^2 up to the origin and is flat at R. Its stream function has derivative rho f(rho) and is itself a smooth function of rho^2 at zero, flat at R, so it belongs to C_c^infinity. Direct differentiation gives strain zero diagonal and off-diagonal rho f'/2 in the polar orthonormal basis. In 0<rho<R, f'=-2rho f/[R^2(1-rho^2/R^2)^2], giving the printed r_V and |V|^2/r_V. That quotient is bounded on the disk and zero off it in the integral convention; hence it is integrable. V=0 off the disk and at its center, so the degeneracy fee is zero. Its eigenline projections have equal squared length |V|^2/2, proving the explicit K_end formula.

5. Conditional consumer and exact scope.

For the last clause only, use the entire entrance in the statement. Facts 8648267cb5989c98 and f8b1ea68664329c2 supply the lower budget under precisely these hypotheses. The local vector is smooth at the central circle: with z_c=X_c+iY_c its meridian components, encoded as V_X+iV_Y, equal -sigma_side mathfrak F'(mathfrak F^(-1)(z_c)) mathfrak F^(-1)(z_c). This is a smooth function of the physical meridian coordinates near zero; the circle chart is smooth and nonsingular there. The local scalar is constant. Thus this pair is prescribed on a full neighborhood of the closed collar, including the central circle. Our explicitly constructed extension is such an extension for all large T. Therefore N_j(T)>=E_s/2+Fwd. Passing to the already proved zero-fee limit gives N_infty,j>=E_s/2+Fwd for each j. Every convex combination obeys the same lower bound. An independent bound of that combination by E_s/2+E_D/k is incompatible with Fgap>0. Alternatively one index would satisfy that upper bound, and for all sufficiently large T its legal cost would be strictly below E_s/2+Fwd by (ii), which is enough for the contradiction. A non-strict E_D/k bound at finite T is not inferred.

No new source bound has been supplied by finiteness, by the end fee tending to zero, or by changing eta. In particular the entire K_j and both complete wall sources remain in (iii). This finishes the full local method theorem, without an original-pair exclusion.
