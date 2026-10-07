# Complete proof of the physical monopole and general real-rate cost estimates

All definitions and quantifiers are those in STATEMENT.md. The proof below supplies the seed, full outgoing transfer, actual-state compactness, center/core reconstruction and all-degree contradictions. It does not assume differentiability of a selected solution graph. All limiting finite angular support is deduced from an assumed small complete response, never imposed on the actual walls.

## 1. Exact seed and complete radial spectrum

The elementary inequalities 3<pi<22/7 imply 0<T<5, 0<a<5/6 and 6<b<7. Indeed ab=T and b=a+2pi, so a=T/b<5/6; also b=pi+sqrt(pi^2+T)<22/7+27/7=7, using pi^2<10. The displayed T satisfies 2T^2+15T+75=20pi^2. With p_*=ab=T and s_*=a+b this gives s_*^2=(2p_*^2+35p_*+75)/5.

The bounds on pi can be checked elementarily: pi=4 integral_0^1(1+x^2)^(-1)dx exceeds four times sum_(j=0)^7(-1)^j/(2j+1)>3; the difference integrand is positive. Polynomial division gives integral_0^1 x^4(1-x)^4/(1+x^2)dx=22/7-pi>0.

For all l the recurrence z_(l+1)=(2l+1)z_l/r-z_(l-1) holds for j,y. Define polynomials

 r^(l+1)j_l=A_l sin r+B_l cos r,
 r^(l+1)y_l=-A_l cos r+B_l sin r,
 A0=1,B0=0,A1=1,B1=-r,
 A_(l+1)=(2l+1)A_l-r^2 A_(l-1),
 B_(l+1)=(2l+1)B_l-r^2 B_(l-1).

Since b-a=2pi, phi_l(b)=(b-a)Q_l/(ab)^(l+1). Reduce A_l,B_l modulo r^2-s_*r+p_* to constants plus linear terms. If these coefficients are A_l,0,A_l,1,B_l,0,B_l,1, then Q_l=A_l,1 B_l,0-B_l,1 A_l,0. Substituting the preceding relation for s_*^2 gives the exact finite identities

 Q0=0, Q1=1, Q2=9+3p_*, Q3=0,
 Q4=-4725-3150p_*-600p_*^2-32p_*^3,
 Q5=-382725-255150p_*-48195p_*^2-2457p_*^3-(9/5)p_*^4,
 Q6=-39293100-23856525p_*-3206385p_*^2
       +163863p_*^3+(189126/5)p_*^4+(5901/5)p_*^5.

These identities follow by the two displayed polynomial recurrences through l=6, so are reproducible rational algebra rather than numerical root locations. Q1,Q2 are positive, Q4,Q5 negative. The positive part of Q6 is at most 1912470p_*^2 for 0<p_*<5, strictly less than 3206385p_*^2; hence Q6<0. If a nonzero radial function at degree l>=7 vanished at a,b, integration of its radial equation would give

 0=integral_a^b [r^2|w'|^2+(l(l+1)-r^2)|w|^2]dr>0,

because b^2<49<56<=l(l+1). Consequently phi_l(b)=0 exactly for l=0,3, covering ALL l. The Wronskian j_l y_l'-j_l' y_l=r^-2 gives phi_l'(a)=-a^-2, and shows H_l(r) is nonzero for real r>0. Each radial Dirichlet solution space at fixed l is one-dimensional. Complete spherical expansion therefore gives the seed axial eigenspace span_R{phi0,phi3 P3}; the full spatial eigenspace has dimension 1+7=8.

Set E_l=H_l(b)/H_l(a). The complete round outgoing operator satisfies E0(P_l)=E_l P_l (E0 denotes the operator, E_0 its degree-zero multiplier). Direct complex division gives

 Im E_l=-phi_l(b)/|H_l(a)|^2.

It is nonzero for every l outside {0,3}. The two resonant multipliers are real, E_0=a/b, and E_3=(a/b)^4(15-6b^2)/(15-6a^2). At a resonant l the two real Bessel vectors at b,a are proportional by E_l; their Wronskian then gives phi_l'(b)=-1/(b^2 E_l). Write gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2E_3).

For later use the complete plane expansion p=sum_(l>=0)(2l+1)i^l j_l(r)P_l(mu) yields

 (M0p)_l=(2l+1)i^(l+1)phi_l(b)/H_l(a).                 (1)

The expansion converges with all derivatives on compact sets by the factorial Bessel series. In particular its degree7 and degree8 coefficients are nonzero by the same radial energy proof. These are necessary functionals of the complete equation, not a truncated equation.

## 2. Complete exterior continuity and bounded normal data

For radial r(theta) near a put X(theta)=r(theta)theta, N=r^2 theta-r grad_S r, J=|N|. With G(x,y)=exp(i|x-y|)/(4pi|x-y|), pull the combined-field trace T_r=1/2+K_r-iV_r to L2(S2). Its integral kernels use N.grad_yG and JG, respectively. The normal numerator vanishes to second order along the diagonal, since N is orthogonal to dX. Taylor's formula in sphere charts bounds each kernel difference from the sphere by C||r-a||_C2 |theta-omega|^-1. The two absolute kernel integrals are finite uniformly; Schur's inequality, proved by Cauchy-Schwarz followed by integration, gives norm convergence T_r->T_a on the COMPLETE L2 space.

At the sphere the outgoing fundamental-solution expansion gives eigenvalues

 tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)]

on every degree, including all azimuthal orders. None is zero: H_l(a)!=0 and real j_l,j_l' cannot vanish simultaneously by ODE uniqueness. The convergent large-order series j_l(r)=r^l/(2l+1)!![1+O(1/l)] and y_l(r)=-(2l-1)!! r^(-l-1)[1+O(1/l)], with their differentiated versions, give tau_l->1/2 on compact positive r intervals. Their remainders follow by factoring the leading term and bounding the successive power-series ratios by C/l, and the derivative inserts only the corresponding polynomial degree. Thus the complete inverse T_a^-1 is bounded. A Neumann perturbation gives uniformly bounded T_r^-1 and norm convergence near a. This is an EXTERIOR inverse, unaffected by a shell resonance.

The combined potential D-iS with density T_r^-1 d is the outgoing Dirichlet solution for boundary data d. Exterior uniqueness follows from the imaginary Green identity on a truncated exterior and the complete outgoing spherical expansion outside a containing sphere: zero boundary trace gives zero far-field norm, all outgoing coefficients vanish, and unique continuation gives zero throughout the connected exterior. Unique continuation here is the elementary analyticity of Helmholtz solutions in fluid balls, obtained for example from their convergent regular spherical expansions and propagated through overlapping balls.

Observation at B is separated from A by a fixed positive distance. The pulled evaluation kernel and its derivatives there converge uniformly and are bounded. Consequently the complete cross-transfer E_S is uniformly bounded L2(S2)->L2(S2) and converges in operator norm to E0. Actual source and observation area/normal factors are in these kernels. In particular this continuity applies to normalized boundary data d_n/t_n if these converge in L2, not merely to unnormalized o(1) data.

We also use uniform convergence of the physical normal derivatives on both walls for the smooth finite incidents here. One can obtain it without a shell inverse. The independently defined seed comparison fields in section3 have C3 boundary discrepancies O(t), uniformly for the compact source cylinder; the remaining plane term has coefficient t and uniformly bounded smooth boundary data. The exterior combined potential gives an O(t) bound on a fixed separated surface. On a fixed truncated fluid collar, flatten the inner boundary by its uniformly C^{2,alpha} radial chart (any fixed 0<alpha<1); the coefficients are uniformly C^{1,alpha}, elliptic, and converge. Homogeneous-boundary difference quotients, followed by the equation for the normal derivative, give the local H3 estimate from H^{5/2} boundary data and the interior H1 norm. Subtract a bounded extension of the boundary data first. The constants are uniform for the C3 graph ball. Equivalently the local Dirichlet Schauder estimate gives a uniform C^{2,alpha} bound from C^{2,alpha} data and an interior bound; it follows by freezing the principal coefficients in half-balls and absorbing their small oscillation. Applying either estimate to the O(t) correction and using compactly smaller collars proves that its normal trace tends to zero uniformly (H3 in three dimensions embeds in C^{1,alpha} for alpha<1/2). At B the separated potential directly gives convergence of all needed derivatives. The prescribed explicit fields' derivatives converge as well. Thus a_S,b_S converge uniformly to

 a_0=gamma(1+zeta P3), b_0=alpha+zeta beta P3.      (2)

These assertions are uniform in the compact u,chi range. Real projections give b_R->alpha!=0, b_I->beta P3; the actual surface Jacobians converge. All multiplication and cross-transfer terms in the physical shape operator L_S are therefore uniformly bounded from the pair of L2 wall spaces to outer L2. No high inverse, analytic width gain, or normal-residual norm equivalence is claimed here.

## 3. Actual compactness and independently defined comparison fields

Suppose t_n->0 is any sequence of the stated actual states. The C3 bound gives a subsequence

 rho_i,n/t_n -> H_i in C2(S2), z_n/t_n -> Z,
 u_n->u_*, exp(i chi_n)->exp(i chi_*).

This follows from Arzela-Ascoli on finitely many charts and the bounds on derivatives through order3. The limits are real and axial. No rate for the parameter convergence or derivative of a selected branch is needed. The exact barycenter condition is integral_S2 mu(a+rho_A)^4 dOmega=0, so its first-order limit gives integral mu H_A dOmega=0.

For l=0,3 define on the complement of its explicit center

 V_l,z(y)=exp(-iz)phi_l(|y+ze3|)P_l((y3+z)/|y+ze3|).

The identity phi_l=-iH_l(a)j_l+i j_l(a)H_l shows that V_l,z-h_l,z is the known outgoing central multipole. Its only singularity -ze3 lies inside A for sufficiently small t, since |z|<=Kt and the inner radius exceeds a/2. Thus it is independently defined and solves Helmholtz on the ENTIRE actual exterior; no unknown field is evaluated through solid. By actual exterior uniqueness,

 U_A[h_l,z]=V_l,z+P_A[-Tr_A V_l,z],
 M_S h_l,z=Tr_B V_l,z-E_S Tr_A V_l,z.             (3)

Ordinary Taylor of this explicit smooth formula on the two compact seed collars gives, with k_i=H_i+Z mu,

 Tr_A V_0,z_n/t_n -> gamma k_A,
 Tr_B V_0,z_n/t_n -> alpha k_B,
 Tr_A V_3,z_n/t_n -> gamma P3 k_A,
 Tr_B V_3,z_n/t_n -> beta P3 k_B.                 (4)

The angular and exp(-iz) variations multiply the seed boundary value zero; this is why the synchronized shift has the PLUS sign Z mu. The remainder is O((||rho||_C2+|z|)^2) for the explicit field, hence o(t). Applying complete operator continuity to these NORMALIZED boundary data proves

 M_S h0,z/t -> L0 k=-gamma E0 k_A+alpha k_B,
 M_S h3,z/t -> L3 k=-gamma E0(P3 k_A)+beta P3 k_B. (5)

It also gives the uniform upper estimate ||M_S h_l,z||_2<=C_K t. For the plane only continuity is needed: M_Sp->M0p. Divide the actual COMPLETE affine zero by t exp(i chi). Its limit is

 L0 k+zeta_* L3 k+exp(-i chi_*)M0p=0.             (6)

This retains both whole walls, the actual outgoing problem and all source-center terms. It subtracts each parameter's own exactly matched seed; it never replaces parameter convergence by an assumed O(t) parameter rate.

## 4. Value-trace lower bound

If the first conclusion failed, choose t_n<1/n and states with ||M_S(h0,z/zeta)||_2/t_n<1/n. Since zeta is uniformly bounded and nonzero, (5) gives L0 k=0. In every degree l the real coefficients satisfy

 a^-2 E_l k_A,l-(ab)^-1 k_B,l=0.

For every l outside {0,3}, its imaginary part and section1 force k_A,l=0 and then k_B,l=0. Hence, in the complete L2 expansion,

 k_A=x0+x3 P3, k_B=x0+(bE_3/a)x3 P3.             (7)

True centering implies H_A,1=0, so (7) also gives Z=0. Now L3 k has degree at most6; E0 preserves each degree. Equation (6) contradicts its degree7 coefficient (1). This proves the uniform existential c_K,t_K by sequential compactness. It does not truncate the physical equation: the hypothetical vanishing complete monopole trace forced finite support only in the limiting tangent.

## 5. Complete spectral tangent check by Green, without a C1 SECTION

This section checks the full shell obligation directly. It is not needed to weaken or replace the degree7 contradiction. At each actual positive-t full zero, Re U and Im U are independent real axial shell eigenfunctions. Otherwise a fixed phase rotation would make U real on an open shell, and Helmholtz analyticity would make it real throughout the connected exterior. But for that fixed state U=t exp(iy3)+O(1/|y|). Taking y=(R,0,0) and (R,0,pi/2) as R->infinity contradicts a common real phase. The regular shifted finite modes decay O(1/|y|); only the plane contributes the two nondecaying limits.

A radial C2 diffeomorphism Psi_n maps the fixed shell to the actual one. The pulled energy/mass coefficients are A_n=det(DPsi_n)DPsi_n^-1 DPsi_n^-T and J_n=det(DPsi_n), converging in C1 to I,1. If three orthonormal axial eigenfunctions at1 existed for arbitrarily small graphs, their pulled H1 bounds and strong L2 compactness would give three orthonormal seed eigenfunctions, contradicting section1. Thus the complete actual axial eigenspace at1 has dimension exactly two. No assertion fixes the other six spatial seed directions at1.

Choose a real actual L2-mass-orthonormal basis u_j,n and pull it to the fixed shell. It solves -div(A_n grad u_j,n)=J_n u_j,n with zero traces and integral J_n u_i,n u_j,n=delta_ij. Energy bounds, compact H1->L2 embedding and the equation give strong H1 convergence along a subsequence to an orthonormal seed basis. For completeness the embedding follows by zero extension to a cube and small uniform high-frequency L2 tails of bounded H1 functions. Rotate the basis by a fixed real orthogonal matrix to match a chosen seed orthonormal basis.

Uniform H2 estimates on the fixed smooth shell follow by interior and boundary tangential difference quotients for uniformly C1 elliptic coefficients, with the equation recovering the second normal derivative. Their right side J_n u_j,n is bounded L2. To upgrade to strong H2, write

 -Delta(u_j,n-u_j)=J_n u_j,n-u_j+div((A_n-I)grad u_j,n).

The right side tends to zero in L2 by C1 coefficient convergence, the uniform H2 bound and strong L2 convergence. The fixed Dirichlet H2 estimate gives strong H2 convergence. The gradient trace map H2->H^{1/2}(boundary) and the convergent actual normal/Jacobian factors then give L2 convergence of true pulled normal derivatives. This proves exactly the order used, not arbitrary high-wall regularity.

Each explicit seed eigenfunction phi_i P_i is defined on the entire actual shell, with its central singularity inside A. Green against each actual eigenfunction gives, with MATERIAL-outward normals,

 integral_Bn phi_i partial_nuB u_j,n dS
       -integral_An phi_i partial_nuA u_j,n dS=0.

Divide by t_n, use ordinary explicit boundary Taylor, the proved normal convergence, and the true surface Jacobians. In the unnormalized seed basis the result is every entry

 D_ij(H)=integral_A H_A alpha_i alpha_j dS
          -integral_B H_B beta_i beta_j dS=0, i,j in {0,3}, (8)

where alpha_0=gamma, alpha_3=gamma P3, beta_0=alpha, beta_3=beta P3. Changing from the actual normalized limit basis is a nonsingular real congruence, so all rows are retained. No differentiable selected graph, sorted eigenvalue or eigenframe is assumed.

For (7), after Z=0, direct integration gives D00=D03=0 and

 D33=(4pi/7)[a^-2-(b^2E_3^2)^-1]x0.

The mixed row cancels exactly, rather than removing x3. The bracket is nonzero: from the explicit E_3 and 0<a<5/6,6<b<7,

 |E_3|/(a/b)<(5/36)^3(279*6/65)=775/11232<1.

Thus x0=0 and only the paired P3 tangent remains. The degree7 argument already excluded it. This verifies the proposed full spectral restriction and its mass/normal factors without adding a hidden inverse premise.

## 6. Exact real reconstruction, weighted constant and source center

The maps R_zeta,S_zeta are real-linear and satisfy F=R_zeta F+zeta S_zeta F. Define U_R,U_I by exp(-i chi)U=U_R+zeta U_I. Both are real shell solutions with zero values on both walls, and their material normal data are a_R,a_I and b_R,b_I. Green applied to either and the actual inner zero solution for any entire incident f gives integral_B b_R M_S f dS=integral_B b_I M_S f dS=0 (complex equalities). For an outgoing field P_A[a_S y], Green gives integral_B b_R E_S(a_S y)=integral_A a_R a_S y and the analogous identity with I. Taking the appropriate real components shows

 integral_B b_R e_S(f)dS=0,
 integral_B b_R A_S y dS=0.                       (9)

Thus if A_S y-e_S(f)=C0+C1P1,S+C2P2,S, its constant is C0=-omega_1 C1-omega_2 C2. This is the COMPLETE weighted constant relation; it is not deletion of a row or a flat-area replacement. By (2), omega_j->0 and their denominators stay nonzero.

Put L_S(y,k)=-E_S(exp(i chi)a_S y)+exp(i chi)b_S k. Real outer recovery in the statement kills the R_zeta component. Its remaining S_zeta component and (9) give the exact whole-function identity

 L_S(y,k)+M_S f=sum_j C_j psi_j,S,
 psi_j,S=-exp(i chi)zeta/c0 (Pj,S-omega_j).        (10)

All high degrees, the weighted constant, actual normals and all surface changes are present. This derivation needs no bound or existence assertion for an inverse high solver; it applies to every real response that satisfies the stated complete high equation.

The true barycenter derivative is ell_S(y)=|A|^-1 integral_A y3 y dS, and the divergence theorem gives ell_S(tau_A)=1. Write (y,k)=X+s(tau_A,tau_B). With D=partial_3-i one has Dp=0 and Dq_z=partial_z q_z. The field DU has incident epsilon Dq_z and inner value exp(i chi)a_S tau_A; its outer value is exp(i chi)b_S tau_B. Actual exterior uniqueness therefore gives the correct sign

 L_S(tau_A,tau_B)=epsilon M_S Dq_z=:W_S.          (11)

Combining (10)-(11),

 M_S f+L_S X=sum_j C_j psi_j,S-s W_S.             (12)

The recovered real center rate s has not been assumed small or free. For example the source f_tr=t epsilon Dq_z has the exact response (y,k)=-t(tau_A,tau_B), C=0, s=-t and X=0. Thus small X,C alone cannot GENERALLY imply s/t->0. The particular monopole requires the next argument.

## 7. Actual residual/center columns and centered-wall lower bound

At the seed psi_j,0=-exp(i chi)zeta Pj/c0. The regular-wave recurrence

 partial_3(j_l P_l)=l/(2l+1)j_(l-1)P_(l-1)
                     -(l+1)/(2l+1)j_(l+1)P_(l+1)

and M0h0=M0h3=0 show that W0=M0Dq0 has only degrees1,2,4. Its degree4 coefficient is

 (W0)_4=-(4/7)exp(i chi)zeta H3(a)phi4(b)/H4(a)!=0. (13)

Every factor was fixed in section1; its modulus is bounded below uniformly on the compact source cylinder. For real (C1,C2,s), the degree4 coefficient of sum Cj psi_j,0-sW0 first bounds |s| by its full L2 norm. Subtracting that multiple of W0, orthogonality of P1,P2 bounds |C1|+|C2|. All these coefficient functionals are bounded on L2. Therefore

 |C|+|s| <= C_* ||sum Cj psi_j,0-sW0||_2.          (14)

The true profiles, b_R weight, Jacobians and source/shape convergence proved above give psi_j,S->psi_j,0 and W_S->W0 uniformly in the same L2 pullback. Perturbing this finite real family absorbs an error smaller than half the lower bound in (14). The COMPLETE physical L_S is uniformly bounded on pairs of L2 wall speeds by section2. Hence (12) yields

 |C|+|s| <= C_1 (||M_S f||_2+||X_A||_2+||X_B||_2). (15)

This is a forward estimate on the actual residual/center columns. It neither promotes a finite solve to a high inverse nor treats their coefficients as free physical loading.

Suppose the centered-wall lower bound failed. Choose states and responses with t_n->0 and ||X_n||_2/t_n->0. Section3 gives ||M_S f||_2=O(t); (15) therefore gives C_n,s_n=O(t_n). Pass to subsequences C_n/t_n->c in R2, s_n/t_n->A in R, together with the actual-state limits. Do NOT set c or A to zero. Divide (12) by t, use (5), and multiply by zeta_* exp(-i chi_*). The limit is

 L0 k+A zeta_* M0D(h0+zeta_*h3)
                      =-(zeta_*^2/c0)(c1P1+c2P2). (16)

The weighted constant was retained before this limit; it vanishes here because omega_j->0 and C/t is bounded. Every non-L0 term in (16) has degree at most4. For every l>=5 the real geometric coefficients therefore satisfy a^-2 E_l k_A,l-(ab)^-1 k_B,l=0. Their imaginary parts and the complete seed spectrum force BOTH coefficients to zero for ALL such l. Thus the limiting actual state k has degree at most4.

Return to the independently known full affine state equation (6). Its non-plane terms L0k+zeta_*L3k have degree at most7. Its degree8 plane coefficient (1) is nonzero by the radial energy identity with 72-r^2>0. Contradiction. Sequential compactness gives the claimed uniform centered-wall lower bound for every complete response, even if its core is nonzero. No core-only lower estimate follows.

## 8. Geometry, norms, original data and precise limits

For t sufficiently small relative to K, both radii are positive and their difference exceeds (b-a)/2. A positive radial graph bounds a smooth embedded ball-like region. Explicitly extend its radial boundary displacement using a radial cutoff zero near the origin and one near its reference sphere; the map r theta -> [r+eta(r)rho(theta)]theta is a smooth diffeomorphism for small C1 displacement. It maps the standard closed ball to the actual closure. Thus each material is simply connected and its boundary is a sphere; its full exterior is connected by radial escape followed by travel on a large sphere. This proves the claimed SC and CB membership for these actual geometries, not a homology-based inclusion for arbitrary manifolds. The positive gap proves distinctness. Both zero walls and outgoing transmission outside B follow from the actual full zero and exterior uniqueness.

The surface Jacobians tend to a^2,b^2 and are uniformly positive, so physical and pullback L2 norms are uniformly equivalent. Any stated stronger analytic norm must use a fixed continuous L2 embedding; no inverse analytic upper bound or normalization gain is inferred from this lower bound. Normal-response residuals require additional correct-order isomorphism estimates and are not covered.

For the specified trial response -(u^2+v^2)Z(f)/(tu), real linearity and the positive bounded factor (u^2+v^2)/u give a positive order-one lower centered-wall norm. This is only that trial. The theorem does not say all legal real parameter rates fail, that a zero-control correction is impossible, or that its lower cost cannot be integrated. There is no new attained t interval or endpoint. For original k,d use y=kO^T x, Oe3=d, x=Oy/k; the plane becomes exp(ik d.x), outgoing conditions and zero walls are preserved, and lengths/norms rescale by fixed powers of k.

The monopole conclusions are proved at this scope. The separate general-rate conclusion is proved next. Application to the old selected states uses their separately recorded summed fixed-width budget and exact full high-response equations. No numerical experiment, old acceptance, finite certificate determinant, free complex source, hypothetical endpoint pair, or differentiable SECTION has entered this proof.

## 9. General legal real rates: full-function separation, including unbounded scaled rates

Use the same actual zero state and write H=q_z, H0=exp(i chi)h0,z, H=H0+zeta H3, with H3=exp(i chi)h3,z. Put D_u=u^2+v^2, kappa=D_u/u and f0=H0/zeta. Define whole physical outer traces

 F_S=M_S p/epsilon,
 B_S=M_S f0/t,
 G_S=-F_S-kappa B_S,
 I_S=i F_S,
 W_S=epsilon M_S DH.

B_S here is a trace column, not the material B or a high-row matrix. Since M_SH=-t M_Sp/epsilon at the ACTUAL zero, direct complex linearity of M_S gives

 M_S(p-H)=F_S,
 M_S H3=-(t/zeta)F_S-M_S f0,
 M_S(iH)=-it F_S.

Substitute the REAL allowed rates into f_all. With A_rate,B_rate from the statement one obtains the exact identity

 M_S f_all=F_S+A_rate G_S+B_rate I_S.             (17)

This is algebra in the complete physical traces. It does not assert complex linearity of any real wall inverse or introduce a second incident plane. For any complete real response to f_all, the already proved reconstruction (12) therefore gives

 F_S+A_rate G_S+B_rate I_S+s W_S=J_S C-L_S X,      (18)

where J_S C=sum C_j psi_j,S includes the true weighted constant, both core coordinates, actual profiles and areas. Recovered center motion remains in s W_S. Every full high row is retained by the response definition.

Here is the nonautomatic all-degree ingredient. Suppose k_A,k_B are real bounded axial functions and, in the COMPLETE round function space,

 L0 k=c F+Q, F=M0p,                              (19)

where c is a complex constant and Q has degree at most4. Then c=0. To prove it, take any l>=5. Section1 gives phi_l(b)!=0. Taking imaginary parts in the l coefficient of (19), using (1) and Im E_l=-phi_l(b)/|H_l(a)|^2, gives the exact cancellation identity

 gamma k_A,l=(2l+1) Im[c i^(l+1) conjugate(H_l(a))]. (20)

No numerical lower bound on phi_l(b) has been assumed. Write c i^(l+1)=A_l+iB_l; the right side is (2l+1)[B_l j_l(a)-A_l y_l(a)]. The real coefficient bound |k_A,l|<=(2l+1)||k_A||_infinity follows from its Legendre integral formula and |P_l|<=1. Meanwhile the COMPLETE fixed-radius radial series give

 j_l(a)=a^l/(2l+1)!! [1+O(1/l)],
 y_l(a)=-(2l-1)!! a^(-l-1)[1+O(1/l)].            (21)

For a direct remainder check, after factoring the leading irregular series term, the absolute ratio at step m is a^2/[2m|2l-2m+1|]. For every integer m>=1 and l>=1, m|2l-2m+1|>=l (check m<=l and m>=l+1 separately; the minimum occurs at an endpoint). Thus the absolute ratios are at most a^2/(2l); for large l their geometric sum is O(1/l). The regular-series ratios are bounded by a^2/[2m(2l+2m+1)] and give the other expansion. These convergent half-integer Bessel series follow by inserting a power series with leading r^l or r^(-l-1) into the radial ODE; the Wronskian and j0,y0 fix the displayed normalizations. The irregular magnitude grows faster than every polynomial, while j_l(a) tends to zero.

On odd l, A_l is plus or minus Re c, and on even l it is plus or minus Im c. If either component were nonzero, (20)-(21) would contradict the bounded-function coefficient bound on that parity subsequence. Hence c=0. This is an infinite-order obstruction for real geometry, not a finite-rank numerical check.

Consider now any limiting actual state from section3. By (5), actual forward continuity and the O(t) bound,

 F_S->F=M0p,
 B_S->B_*=exp(i chi_*) L0 k/zeta_*,
 W_S->W_*=exp(i chi_*) M0D(h0+zeta_*h3),
 G_S->G_*=-F-kappa_* B_*, I_S->iF              (22)

in whole-wall L2. These limits satisfy the ACTUAL base-state identity (6). The functions k_A,k_B are real C2, hence bounded. The source-center function W_* has degree at most4 and its degree4 coefficient (13) is nonzero.

The FOUR functions F,G_*,iF,W_* are independent over R. Indeed suppose real a0,a1,a2,a3 satisfy a0 F+a1 G_*+a2 iF+a3 W_*=0. If a1!=0, rearranging gives (19) with

 c=zeta_* exp(-i chi_*)(a0-a1+i a2)/(a1 kappa_*),
 Q=(a3 zeta_*/(a1 kappa_*))M0D(h0+zeta_*h3).

The just-proved all-degree fact forces c=0, so a0=a1 and a2=0. Then L0k has degree at most4. For every l>=5, reality of both coefficients and Im E_l!=0 force k_A,l=k_B,l=0. Thus k has degree at most4, contradicting degree8 in (6), exactly as in section7. Therefore a1=0. Now (a0+i a2)F+a3W_*=0; degree8 forces a0=a2=0 and the nonzero degree4 of W_* forces a3=0. This proves independence for EVERY possible normalized actual-state limit, not for a chosen hypothetical tangent.

There are sigma_K>0 and sufficiently small t_K such that for ALL real vectors a in R4 on every stated actual state,

 ||a0 F_S+a1 G_S+a2 I_S+a3 W_S||_2 >= sigma_K |a|. (23)

Otherwise choose t_n<1/n, actual states, and real unit vectors with the left side less than 1/n. The normalized C3 compactness and source compactness give (22); unit vectors have a convergent subsequence. The limit is a nonzero real dependence, contrary to the previous paragraph. This proves the uniform existential lower bound and controls unbounded rate sequences by homogeneity; no rate bound was inserted into the compactness argument.

Apply (23) to a=(1,A_rate,B_rate,s), and use (18). Actual bounded normals, full outgoing transfer and bounded residue profiles give uniformly

 sigma_K sqrt(1+A_rate^2+B_rate^2+s^2)
       <= ||J_S C-L_S X||_2
       <= C_K (|C|+||X_A||_2+||X_B||_2).          (24)

This proves (R). The two core equations remain exactly C1=C2=0. If they hold, their weighted constant also vanishes and the complete physical tangent obeys all shell Green/Hadamard constraints; spectral elimination supplies no additional arbitrary loading. Thus (24) transfers to a geometry lower bound on any feasible exact-core tangent. It does not make the core equations feasible or infeasible. All tail-to-core and core-to-tail terms are implicit in the exact whole-function high response; none has been omitted in the complete outgoing trace estimate.

This concludes the theorem's additional general-rate claim. Its cost is a local positive lower bound per unit t speed, not a barrier to finite positive motion, an analytic upper inverse estimate, a signed global crossing, or an endpoint exclusion. No larger attained state region, nonlinear realization, positive cumulative gap/width budget or original-plane pair has been proved.


---

# Dependency boundary

The carrying object is exactly STATEMENT.md and PROOF.md in this directory. The proof is self-contained at the standard PDE/functional-analysis level: complete outgoing layer representation and kernel bounds, radial ODE recurrence/energy, elementary compactness, ordinary boundary Taylor, real Green identities, fixed smooth-domain elliptic and trace estimates. It is not a formal proof.

No previous project verdict, interval determinant, local analytic inverse, degree result, reflection theorem, or selected-SECTION regularity is a mathematical premise of the stated theorem. Its actual state class explicitly requires complete affine zero and fixed O(t) C3 geometry/source-center budgets. It does not assert existence in that entire class. Its second conclusion concerns every real response satisfying the explicitly stated complete high equation, rather than assuming existence or a bound for an inverse.

The seed constants, Bessel recurrence and complete spectrum are rederived in PROOF section1; their provenance is the exact C103 seed proof. Only that elementary radial content is reused, not the C103 reflection exclusion. C101's actual finite-inner-wall exclusion is not used: actual walls in this theorem may have infinitely many harmonics. Only a hypothetical normalized vanishing limit is forced to have finite support.

The exact physical reconstruction and weighted constant are proved in section6. Source-center motion is retained, and a counterexample explains why deleting it by centering would be invalid. The additional actual finite-column argument, not an old inverse upper bound, supplies its control for the particular monopole. There is no claimed lower estimate in a normal residual norm.

OLD_SECTION_APPLICATION.md records separately how the original complete selected-section premises imply these budgets and provide responses. It is a conditional application to an already constructed subclass, not an additional existence theorem included in the carrying statement. No new fixed-target interval is asserted. Its old numerical certificate premises remain the exact old premises; no unexecuted or inherited verification is claimed.

The additional general real-rate estimate is proved in PROOF section9 using the same actual state class and exact complete response equations. Its new ingredient is an all-degree real monopole/plane coefficient test and uniform compactness of the actual normalized full trace columns. It does not infer separation from separate column norms, assume bounded source rates, or use a finite Gram determinant. The fixed-radius Bessel asymptotic and its full series remainder argument are included explicitly. Original two-core feasibility and nonlinear continuation remain outside the conclusions.

No external public paper is a carrying dependency. No downloaded public paper, private model stream, old report or service verdict is included in this packet. Reviewers should reconstruct the mathematical claims without reading outside this packet before their first report. Author provenance and contribution comparison are maintained separately by the lead, outside this review object.


---

# Application to the original selected subclass, with its premises retained

This is a conditional old-local application, not a new existence theorem or a premise of the standalone theorem. Assume the COMPLETE original corrected C095 SECTION construction, including its actual full infinite real inverse, Hilbert completion, finite certificate and infinite-tail hypotheses, deformed reflected-product bounds, normal/flux reciprocal margins and analytic iteration on one fixed neighborhood. No old verdict is a premise; the new theorem itself does not need those premises.

The specific source input is (1-t)q0(u,chi)+tp at fixed v=1/10 and the original compact u interval. Its initial residual e0 is at most C t uniformly. In the original iteration delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n, and the complete estimates are

 e_n <= A_*^-1 2^(-40n)(A_* e0)^(2^n),
 ||Phi_(n+1)-Phi_n||_(12,H_(n+1)) <= C delta_n^-15 e_n,
 |Q_(n+1)-Q_n|+|d_n| <= C e_n.

For A_*e0<1/2, summing gives

 sum e_n <= e0/(1-2^-40),
 sum delta_n^-15 e_n <= 2^15 delta0^-15 e0/(1-2^-25).

Consequently ||Phi-bw||_(12,H_infinity)+|Q-a/b|<=Ct on the COMMON retained annulus, where H_infinity=H_initial-8delta0 remains strictly larger than max_I log(1/Q) plus the original positive margin. This proves an O(t) bound on that fixed width; continuity alone would not prove it. No shrinking t-dependent disk or real-to-complex supremum inference is used.

For r=1,Q the physical meridian embedding uses w_+=r exp(i theta), w_-=r exp(-i theta), mu=cos theta,

 M_r=(Phi(w_+)-Phi(w_-))/(w_+-w_-),
 Z_r=(Phi(w_+)+Phi(w_-))/2,
 X_r(omega)=(r M_r omega1,r M_r omega2,Z_r).

The divided difference is Phi' at coincident arguments. Laurent expansion expresses symmetric sums and divided differences in Chebyshev polynomials, proving holomorphy through both poles and uniform convergence on a fixed smaller angular ellipse. Cauchy estimates therefore give X_1-b id=O(t), X_Q-a id=O(t) in every fixed needed C^m and on one smaller fixed complex neighborhood. The Q change is included.

Put s(omega)=sqrt(X_r(omega).X_r(omega)) with the branch near its positive seed radius, and F(omega)=X_r(omega)/s(omega). F is C1 close to the identity. In fixed local sphere charts its inverse is a contraction, uniformly on slightly smaller real and complex domains. The inverses agree on overlaps. On the real sphere the near-identity local diffeomorphism is a covering of degree one, hence a global diffeomorphism. Thus rho=s composed with F^-1 minus the seed radius is O(t) in every fixed C^m and on a fixed smaller analytic neighborhood. This is the same physical wall, not a new solution.

For the uncentered inner material, volume=(1/3)integral(a+rho)^3 and third moment=(1/4)integral mu(a+rho)^4. The volume is uniformly positive and the moment is O(t), so its true barycenter z is O(t). Translate both embeddings by -ze3 and repeat the same radial conversion; all stated bounds persist with fixed margins. The plane stays exactly unchanged after multiplying the translated field by exp(-iz), while q0 becomes exactly q_z. This proves the actual synchronized center convention and fixed C3 budget K. No differentiable or simple zero of the selected finite control map is assumed.

At a zero of the selected final controls, c1=c2=0 EXACTLY. The old control-loop existence argument supplies such points for every sufficiently small t under its full original premises; no continuous parameter selection is claimed here. The complete old high solver and real outer recovery obey the whole-function equations stated in the new theorem, with actual transported Legendre profiles converging to P1,P2 on the radial spheres. Their weighted constant is recovered by actual Green, as in PROOF section6. Hence every such response is covered by the new lower bound, without invoking an old inverse UPPER bound for the lower-bound proof.

This application does not enlarge the old selected region, prove its finite certificate anew, transplant fixed-v inverse estimates to other v, or reach t=1/2 or t=1. It explains the nonvacuous intended old subclass while keeping the standalone physical theorem's hypotheses distinct from old existence evidence.
