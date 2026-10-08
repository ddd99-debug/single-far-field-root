# S2/002 — solved Fresnel source and finite positive-radius realization

AUTHOR derivation, not nonauthor review or verification. This is the single bounded follow-through of S2/001. The result is a growing-support shielding mechanism for disconnected additions. It is not a CB or SC construction. The actual fixed backgrounds, unit plane, full Green response and 4 pi normalization are those in S2/001.

## 1. Precise diagnostic and the fixed-background bounds used

Fix real sigma>0 and A>0. For large R put L=A sqrt(R), Omega_L={z in d-perpendicular: |z|<L}, and x_z=-Rd+z. All x_z and their small collars lie outside a fixed enclosing sphere for both actual backgrounds. Define, on L2(Omega_L),

    H_j a(z)=4 pi sigma integral_Omega G_j(x_z,x_z') a(z') dz',
    A_j^s=I+H_j,     f_j(z)=U_j(x_z),
    Q_j^s a(theta)=4 pi sigma integral_Omega U_j(x_z;-theta) a(z) dz.

The superscript s denotes a mathematical sheet equation, not a physical sound-soft screen. No physical complex loading is introduced: sigma is a positive real capacity per unit area and the source is exactly f_j.

The complete fixed-background solver and outgoing representation give, uniformly in this remote region,

    |s_j(x_z)| <= C_src/R,
    |R_j(x_z,x_z')| <= C_D/R^2,
    |R_1-R_2| <= C_12/R^2.                              (1.1)

The same estimates hold with any fixed finite number of Cartesian derivatives, with their own fixed constants. To reconstruct them, apply the actual outgoing old-boundary solution map to -Phi(.-x_z') on the WHOLE old boundary, whose trace and differentiated traces are O(1/R). Represent its output through both Cauchy traces on a fixed enclosing sphere, giving another factor O(1/R) at x_z. This uses each own exterior, not an extension through either material. The ordinary fixed-background Dirichlet problem and this argument were read in D2_001 section 6.

For the auxiliary incident family, set B(omega,theta)=F_1(omega;-theta)-F_2(omega;-theta). The corresponding complete outgoing expansion has a remainder O_(L2_theta)(R^-2), uniformly in omega near -d. Put C_ang equal to a bound for ||grad_omega B(omega,.)||_L2 on that neighborhood, and C_ret equal to a bound for that radial remainder. These follow from differentiation of the ACTUAL smooth plane data on the two fixed old walls followed by their fixed solvers. They are independent source-family constants, not multiples of ||F||.

## 2. The transverse kernel supplies its own inverse estimate

Write H_0 for the free part. Its exact kernel is

    sigma exp(ik|z-z'|)/|z-z'|.

It is bounded on the finite disk: the absolute kernel integral is at most 4 pi sigma L. Its Hermitian real quadratic form is nonnegative. Here is a derivation, including the outgoing sign.

Use the transverse Fourier transform fhat(q)=integral_R2 exp(-i q.z)f(z) dz, inverse factor (2 pi)^-2. For the three-dimensional outgoing fundamental solution, first replace k by k+i epsilon, epsilon>0. Fourier transformation of (Delta+(k+i epsilon)^2)Phi=-delta leaves the one-dimensional equation in the normal coordinate t. The decaying solution and its derivative jump -1 give

    Phi_hat(q,t)=i exp(i kappa(q)|t|)/(2 kappa(q)),
    kappa(q)=sqrt((k+i epsilon)^2-|q|^2),
    Re kappa>0, Im kappa>0.

At t=0, Re(i/kappa)=Im(kappa)/|kappa|^2>0. Extend a disk function by zero, use Plancherel, and then let epsilon decrease to zero. On the finite disk the kernel converges in operator norm by its explicit exp(-epsilon r) factor and an integrable Schur majorant. Consequently

    Re <H_0 a,a> >= 0,     Re <(I+H_0)a,a> >= ||a||_2^2. (2.1)

At the level of limiting Fourier multipliers, the free sheet multiplier is 2 pi i sigma/sqrt(k^2-|q|^2) for |q|<k, and 2 pi sigma/sqrt(|q|^2-k^2) for |q|>k. The grazing singularity is not discarded or replaced by a uniform radiation-operator bound.

Bound the actual old return by

    ||H_j-H_0|| <= 4 pi sigma C_D |Omega_L|/R^2
                   =: delta_R <= C_(fixed) / R.         (2.2)

For R sufficiently large, delta_R<=1/2. Thus Re<A_j^s a,a>>=||a||^2/2. This proves invertibility with norm at most 2: the lower bound gives an injective operator with closed range, and the same real quadratic bound for the Hilbert adjoint makes the orthogonal complement of the range zero. All operators here are bounded for each finite L. No inverse was assumed.

Let a_j=(A_j^s)^-1 f_j. The actual source bound gives

    ||a_j||_2 <= C L,
    h_R:=f_1-f_2-(H_1-H_2)a_2,
    ||h_R||_2 <= C[L/R + L^3/R^2] <= C L/R,
    ||a_1-a_2||_2 <= 2 ||h_R||_2 <= C L/R.              (2.3)

In the last inequalities L^2=A^2 R; A,sigma,k and the two backgrounds are fixed. The full old-return feedback is the second term of h_R.

## 3. Solving the actual disk source in normalized L2

Put gamma=2 pi sigma/k, c=i gamma and T=(1+c)^-1. We now justify, rather than assume, the constant bulk source profile. For z=L u, |u|<1, the distance from u to the unit disk boundary along e_phi is

    ell_u(phi)=-u.e_phi+sqrt(1-|u|^2+(u.e_phi)^2)>0.

Polar coordinates about z give the exact finite-disk identity

    H_0 1(Lu)
      =sigma integral_0^(2pi) integral_0^(L ell_u(phi)) exp(ikr) dr dphi
      =c + sigma/(ik) J_L(u),
    J_L(u)=integral_0^(2pi) exp(ik L ell_u(phi)) dphi.  (3.1)

The constant whole-plane value c is the outgoing Abel value; the boundary term J_L has not been thrown away. At u=0 it has magnitude 2 pi for every L, so uniform pointwise convergence of this trial residual would be FALSE.

Nevertheless J_L(u)->0 for every fixed 0<|u|<1. Rotate u to (r,0). As a function of cos(phi), ell has derivative

    -r+r^2 cos(phi)/sqrt(1-r^2+r^2 cos(phi)^2),

which is strictly negative for 0<r<1. On each open semicircle its phi derivative is nonzero. Delete small neighborhoods of 0 and pi; integration by parts on the remaining closed intervals makes the integral tend to zero, while the deleted intervals contribute at most their lengths. Taking those lengths to zero proves the claim. Since |J_L|<=2 pi, dominated convergence gives the explicit diagnostic error

    E_L=(integral_(|u|<1) |J_L(u)|^2 du)^(1/2) -> 0.   (3.2)

This is an exact integral error with an analytic convergence proof, not a numerical scan or a proposed convergence rate.

Test a_trial=exp(-ikR)T in the ACTUAL sheet equation. Because (1+c)T=1,

    ||A_j^s a_trial-f_j||_2
       <= (sigma |T|/k) L E_L + C L/R.

The second term includes BOTH (H_j-H_0)a_trial and the old scattered source. Applying the proved inverse,

    ||a_j-exp(-ikR)T||_2 <= C L [E_L+R^-1].            (3.3)

This proves area-normalized L2 convergence for the full original-plane source without prescribing the physical charges and without claiming pointwise convergence at the disk center.

## 4. Complete angular radiation of the paired source difference

For a mathematical sheet density a let w=4 pi sigma integral G_j(.,x_z)a(z)dz. It is outgoing, has zero trace on every old wall, and has distributional source -(4 pi sigma a)delta_plane. Its trace is H_j a. Applying the sesquilinear Green identity on both sides of the sheet, or first using a smooth density supported away from its edge and then taking an L2 limit, gives

    c_rad ||Q_j^s a||_L2(S2)^2
       =4 pi sigma Im <H_j a,a>
       =4 pi sigma Im <A_j^s a,a>,
    c_rad=k/(16 pi^2).                                (4.1)

The derivative jump is -4 pi sigma a. This fixes the positive sign. The self term <a,a> is real. The layer is a mathematical source in the old fluid, not a continuation of a physical total field through a new solid. The formula can also be reconstructed directly from the full flux calculation in D2_004 section 4.

Use (4.1) with a=a_1-a_2 and its exact equation A_1^s a=h_R. Equations (2.3) give

    ||Q_1^s(a_1-a_2)||_L2
       <= sqrt(4 pi sigma/c_rad) sqrt(||h_R||_2 ||a_1-a_2||_2)
       <= C L/R.                                     (4.2)

This is a bound on the fully solved difference source. It does not assert a disk-size-independent norm for Q_j^s on arbitrary L2 sources. In particular it retains the grazing angular sector.

## 5. Off-axis return, all-angle remainder and the nonzero correction

At x_z write r_z=sqrt(R^2+|z|^2), omega_z=x_z/r_z. The exact far expansion of the auxiliary family is

    U_1(x_z;-theta)-U_2(x_z;-theta)
      =exp(ikr_z)/(4 pi r_z) B(omega_z,theta)
          +e_R(z,theta),
    ||e_R(z,.)||_L2 <= C_ret/R^2,
    ||B(omega_z,.)-F||_L2 <= C_ang |z|/R.              (5.1)

Here B(-d,theta)=F(theta) by reciprocity. Define an ACTUAL solved scalar

    t_R=sigma integral_Omega exp(ikr_z) a_2(z)/r_z dz.  (5.2)

Then

    (Q_1^s-Q_2^s)a_2=t_R F+e_ang,
    ||e_ang||_L2
      <= C sigma [C_ang L^3/R^2+C_ret L^2/R^2],        (5.3)

using ||a_2||_1<=sqrt(pi)L ||a_2||_2<=C L^2. The constants in (5.3) explicitly retain the actual angular source derivatives. No angular modes are truncated, and no estimate by a multiple of ||F|| is silently used.

Equation (3.3), followed by z=sqrt(R)zeta and the uniform Fresnel expansion, proves

    |t_R-t_infty| <= C[E_L+R^-1],
    t_infty=sigma T integral_(|zeta|<A) exp(ik|zeta|^2/2) dzeta
            =c/(1+c)[1-exp(i phi)],
    phi=k A^2/2.                                     (5.4)

Indeed the density replacement costs at most sigma R^-1 sqrt(pi)L times (3.3). The phase error is O_(k,A)(R^-1), and R/r_z=1+O_A(R^-1). The polar area integral is (2 pi/(ik))(exp(i phi)-1); its sign produces exactly (5.4).

The complete sheet pair output therefore satisfies

    F^s_R := F-Q_1^s a_1+Q_2^s a_2
             =alpha F+o_(L2)(1),
    alpha=(1+i gamma exp(i phi))/(1+i gamma),
    ||F^s_R-alpha F||_L2
       <= C_1 ||F||[E_L+R^-1]+C_2[R^-1/2+R^-1].      (5.5)

C_2 depends on the actual source/return/angular constants of the fixed pair. This remains an absolute error bound if F is very small or zero.

In particular

    |alpha|^2=1-2 gamma sin(phi)/(1+gamma^2).

The REAL positive choice sigma=k/(2 pi), A^2=pi/k gives gamma=1, phi=pi/2 and alpha=0. Thus the transverse source does not suffer the axial large-count suppression of its return coefficient: t_R->1 for this sheet diagnostic. This is a linear passive source calculation with the actual incident plane, not an arbitrary complex loading.

## 6. Separate positive-thickness realization: geometry and full inverse

We next justify that the diagnostic can be approximated by actual finite positive-radius sphere additions. Fix R first. For mesh spacing h>0 take all closed square cells C_i of side h contained in Omega_L, with centers z_i. Discarding any cells meeting the disk boundary leaves a union Omega_h whose omitted area is O(Lh+h^2). Let

    b=sigma h^2,   x_i=-Rd+z_i,   y_i(xi)=x_i+b xi,
    B=N b=sigma |Omega_h| <= sigma pi L^2.

Choose h so small that b<h/4 and kb<=1/4. There are finitely many disjoint balls, each of strictly positive radius. Each actual material is D_j union these balls. Its fluid is connected, all old walls remain, and the material is disconnected. No tubes or new connecting walls are introduced.

Use the complete sphere operator A_j from S2/001 in l2 X. Its comparison operator is diag(S_0) plus a planar constant-mode matrix. In the normalized constant harmonic e=1/sqrt(4 pi), the point off-diagonal matrix is

    M_point,il=4 pi b Phi(z_i-z_l), i!=l; M_point,ii=0.

The corresponding averaged planar matrix, INCLUDING its finite self-cell entry, is

    M_cell,il=(4 pi sigma/h^2) integral_Ci integral_Cl Phi(z-z') dz' dz. (6.1)

This is the compression of the planar operator H_0 to the orthonormal cell functions 1_Ci/h. Thus Re<M_cell c,c>>=0 by (2.1). Every nonconstant sphere mode remains in diag(S_0); it is not discarded in this comparison.

Here are sufficient complete error estimates. With C independent of h at fixed k,sigma,L, let

    V_h=1+log(1+L/h)+kL,
    epsilon_h=C[kb + sigma h V_h + sigma b V_h].        (6.2)

The full free sphere operator differs from diag(S_0) plus M_cell acting on the constant coefficients by an l2 X -> l2 Y operator of norm at most epsilon_h. In particular epsilon_h->0 for fixed R. Details:

* The self kernel S_(kb)-S_0 has norm O(kb), including its imaginary part. Its value and separate first surface derivatives follow directly from (exp(i kb |xi-eta|)-1)/(4 pi |xi-eta|).
* For separated centers at distance s>=h, the actual cross kernel differs from its center value, in value and separate first sphere derivatives, by at most C b^2(k/s+1/s^2). Annular grid sums give the scalar row and column bound C (b^2/h^2)[kL+1+log(1+L/h)] = C sigma b V_h.
* For nonneighboring cells, the cell average differs from the center kernel by at most C b h(k/s+1/s^2). The same grid sums give C sigma h V_h. For the bounded number of neighboring cells, rescaling to unit squares bounds both the point term and the integrable average by C sigma h. The self-cell average is also O(sigma h). This treats the near-diagonal singularity instead of differentiating it across touching cells.
* To pass from a sphere kernel with bounded value and separate first surface derivatives to X->Y, apply the L2->H1 Schur bound to the kernel, the H^-1->L2 bound to its adjoint, and interpolate; conversion to the displayed harmonic norms costs only an absolute constant. This is the full trace-space estimate derived in D2_001 section 2. Applying scalar Schur to block norms proves the sequence estimate. There is no harmonic cutoff.

The actual old reflected kernel, including every diagonal term and its sphere derivatives, has norm at most C_D B/R^2. Consequently

    Re [A_j v,v] >= [1-epsilon_h-C_D B/R^2] ||v||_l2X^2. (6.3)

First choose R so large that the last subtraction is <=1/4 for both backgrounds, using B<=sigma pi A^2 R. Then choose h so small that epsilon_h<=1/4. The full finite-sphere inverse exists and has norm at most 2, by the lower-bound/adjoint argument on the S_0 Hilbert scale. This is a new planar coercivity proof, not an application of the commensurate axial inverse.

The exact solutions impose zero values on all sphere walls by layer continuity and on all old walls by the defining Green kernels. Their corrections are outgoing. Exterior uniqueness identifies them with the actual physical fields under the unchanged p. No sphere interior pole was divided out; full coercivity pays the chosen representation.

## 7. Fixed-R convergence: full densities and complete output

The following order of limits is essential: fix R and its finite disk, then let h decrease to zero. A subsequent diagonal selection will vary R. No uniform homogenization error in R is assumed.

Let P_h be cell averaging onto piecewise constant functions supported on Omega_h, considered as an orthogonal projection in L2(Omega_L). P_h converges strongly to I: continuous functions are approximated on the cells and the omitted boundary strip has vanishing area; extend by L2 density. Let a_j^h solve the finite Galerkin equation

    P_h A_j^s a_j^h=P_h f_j,    a_j^h in range(P_h).

The coercivity from section 2 proves existence and an inverse bound at most 2. Since P_h a_j is an admissible trial,

    ||a_j^h-P_h a_j||_2
       <=2 ||A_j^s|| ||a_j-P_h a_j||_2 ->0.             (7.1)

Thus a_j^h->a_j in L2 at this fixed R, with no assumed pointwise regularity at the disk edge. Denote its constant value on C_i by a_j,i^h and form the FULL sphere-space trial

    vhat_j,i(xi)=sqrt(b) a_j,i^h,
    ||vhat_j||_l2X^2=4 pi sigma ||a_j^h||_2^2.          (7.2)

This constant trial is used only to estimate the residual of the complete sphere equation; the actual density is not constrained to be constant. The free difference is estimated by (6.2). On the fixed compact disk the reflected kernel and source are smooth. Their cell-average versus sphere-value errors obey, for a finite fixed-R constant C_R,

    ||A_j vhat_j-g_j||_l2Y
      <= [epsilon_h+C_R(h+b) B] ||vhat_j||_l2X
                     +C_R(h+b) sqrt(B)
      =: rho_j(R,h) ->0.                              (7.3)

Here the last source bound follows by one Cartesian derivative of U_j and one sphere derivative; the background bound uses derivatives in both source and observation variables. These are the actual finite forward-family norms, not ||F||. Equation (6.1) gives exactly the 4 pi and h^2 factors in this residual comparison.

Let v_j be the actual full sphere solution. Then

    ||v_j-vhat_j||_l2X <=2 rho_j(R,h).                 (7.4)

For any full sphere density v the exact outgoing flux identity is

    c_rad ||Q_j v||_L2(S2)^2=Im[A_j v,v].              (7.5)

Its proof adds the exterior and interior Green identities across each sphere; the density jump is -tau_i/b, the pairing is weighted by b, and every old wall contributes zero. This is the D2_004 flux calculation without its axial rephasing. For v=v_j-vhat_j, A_j v=-(A_j vhat_j-g_j). Combining (7.4)-(7.5),

    ||Q_j(v_j-vhat_j)||_L2 <=sqrt(2/c_rad) rho_j(R,h).  (7.6)

Thus every density harmonic and its complete angular radiation are controlled by the actual residual, even if an unrestricted far-field operator norm grows with disk size.

Finally, the smooth fixed-R auxiliary source family U_j(x;-theta) gives

    ||Q_j vhat_j-Q_j^s a_j^h||_L2 ->0.                 (7.7)

Indeed the sphere integral differs from 4 pi U_j(x_i;-theta) by O_(L2_theta)(b), while its cell counterpart differs by O_(L2_theta)(h). Sum with b|a_j,i^h|; the sum is bounded by sigma sqrt(|Omega_L|)||a_j^h||_2. Equations (7.1) and boundedness of Q_j^s on this fixed disk then yield

    ||F_j,R,h - [F_j-Q_j^s a_j]||_L2 ->0, h->0.       (7.8)

This is positive-radius realization of the full diagnostic response, individually for each background. It is not only convergence of a scalar return or a finite set of angles. Define epsilon_real(R,h) as the sum over j of the explicit terms in (7.6), (7.7), and ||Q_j^s(a_j^h-a_j)||. It tends to zero for each fixed R and remains SEPARATE from the large-R source error E_L.

## 8. One diagonal family and its exact scope

For each sufficiently large R, choose a sufficiently small positive h(R) such that the separation/coercivity conditions above hold and epsilon_real(R,h(R))<=R^-1. One may additionally require h(R)<=R^-1. Existence of such a positive choice follows from section 7; no numerical scattering or search for a root is involved. Every member is a finite collection of genuine positive-radius sound-soft balls, with its exact solved nonlinear multiple scattering response.

Combining (5.5) and (7.8),

    ||[F_1,R,h(R)-F_2,R,h(R)]-alpha[F_1-F_2]||_L2 ->0. (8.1)

For sigma=k/(2 pi), A^2=pi/k this tends to zero. If F is nonzero, any prescribed fixed fractional reduction is therefore achieved for SOME finite R and positive h sufficiently small. This is an existence statement for disconnected actual additions and a full far-field norm, not a computed geometry certificate, exact zero, complex charge control, connected-material near-root, or CB counterexample. No arbitrary matched background pair was assumed.

No radius Taylor series is used in (7.4)-(8.1). Each radius is positive and each response is solved on its actual walls; full nonlinear multiple scattering is present. The mathematical sheet and discretization errors have not inherited acceptance from one another.

## 9. Paid geometric costs and the precise mechanism boundary

For this family,

    N h^2 -> pi A^2 R  (fixed R, h->0),
    sum_i b_i = sigma |Omega_h| ~ sigma pi A^2 R,
    total added sphere area =4 pi sigma^2 h^2 |Omega_h|,
    total added sphere volume =(4 pi/3) sigma^3 h^4 |Omega_h|.

The last two may be small; this does NOT control support, connectedness or reach. All centers have axial coordinate -R. Any material containing both the fixed nonempty old background and even one added ball has diameter at least R-C_old-b. Consequently no subsequence of this R->infinity construction has a common bounded support, including after any proposed connecting material is added. Any connected path from an old point to the array has length at least R-C_old-b.

With h(R)<=R^-1, the ball radius b=sigma h(R)^2 tends to zero. The reach of the whole disconnected boundary is at most b: a sphere center has many closest boundary points at distance b, and the other components are farther away. Thus no uniform positive reach or uniform curvature bound follows. The component count diverges and the sum of positive radii grows linearly with R. Identical added walls are exposed in both problems. Attaching positive-thickness material would change the actual source, Green kernel and all new walls; no estimate here pays that change.

Therefore this variant establishes growing-support shielding, not a bounded-geometry reusable CB correction. The fixed finite all-angle gain does not close the original terminal bridge. This is the requested substantive boundary at which to STOP this one layout variant; no further radii, paraboloids, tubes or screens are proposed here.

The single next unpaid arrow is: realize a nonvanishing full all-angle correction in the ORIGINAL connected-material class, with the complete new-wall response and cumulative support/reach costs controlled. The present R->infinity mechanism cannot itself supply the bounded-support part, by the explicit diameter lower bound.

## 10. Dependency, limitation and reproducibility audit

Dependencies actually used: the fixed smooth-obstacle direct problem; complete Green representation and remote derivative estimates; full sphere trace norms/kernel interpolation; mixed reciprocity; the outgoing flux identity. These were read in D2_001–004 as mathematical source and their applicable arguments are stated above. No axial coercivity, axial source-suppression theorem, verdict, hypothetical same-data pair, external unexamined paper, numerical claim or formal proof is used.

The planar Fourier identity, finite-disk source estimate, old-return bound, Galerkin realization and geometric limitation are derived here. Reproduction requires only following sections 2–9 with the two fixed actual forward-family norms and retaining the order of limits. There is no asserted rate for E_L or a uniform-in-R rate for epsilon_real. Selection of h(R) is an analytic existence selection, not a computable certificate. Full angular L2 is the output norm; no uniform positive-angular-derivative conclusion is claimed.

Author self-check covers the plus sphere parametrization, 4 pi capacity factor, area h^2, outgoing Fourier sign, the center exception in (3.1), all old returns, angular-source derivatives, density-residual flux estimate, and the separation of the two limiting errors. Independent review NOT_RUN; service NOT_SUBMITTED; formalization NOT_FORMALIZED. These are actual states, not verifier verdicts.

## 11. Scoped author theorem (last)

For any two fixed actual bounded smooth sound-soft backgrounds with connected own exteriors, any fixed k>0 and coefficient-one original plane exp(ik d.x), and any positive real sigma,A, there exists a family of finite common disconnected sphere additions with centers on the disk x=-Rd+z, z perpendicular d, |z|<A sqrt(R), and positive radii b=sigma h(R)^2, such that all own old/new walls and full physical outgoing scattering are satisfied and (8.1) holds with alpha=(1+i gamma exp(i phi))/(1+i gamma), gamma=2 pi sigma/k, phi=k A^2/2. The choices sigma=k/(2 pi), A^2=pi/k give full paired far-field norm tending to zero. The family necessarily has unbounded support as R grows; the selected realization has vanishing boundary reach and disconnected material. It proves neither an exact equal-data pair nor a CB/SC result. Proof: sections 1–9, with the stated fixed-background dependencies and separate realization error. Terminal lane verdict remains CHECKPOINT.
