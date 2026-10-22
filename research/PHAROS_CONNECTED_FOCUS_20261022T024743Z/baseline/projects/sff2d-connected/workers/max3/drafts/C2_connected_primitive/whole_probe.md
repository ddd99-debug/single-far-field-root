# C2 first connected-reflector probe: a complete physical candidate and a quantified unresolved correction

Author: max3. Continuation round, 2026-10-21 UTC / 2026-10-22 Asia/Shanghai.

**Status.** This is one author-level, unverified proof/failure candidate for the assigned E1/E2 primitive. It does not assert a connected illumination theorem, a counterexample to that theorem, or equal far fields for an original obstacle pair. TASK.md forbids a fact submission without an individual gate; no submission was made. The disconnected-screen estimates below are internal steps of this candidate, not separately accepted building blocks. No computation is used.

The substantive outcome is threefold. There is now an explicit analytic positive-thickness family with two real controls and prescribed joining-arm motion. The complete two-screen comparison problem admits the proposed Fresnel/return estimates, with a specified scalar real-rank margin. For the actual connected family an exact whole-boundary correction has been isolated, and its added plane-wave load is at least c sqrt(R), while its central kernel norm is at least c. Thus the proposed small-norm proof does not extend to the arms. This is a failure of that estimate, not proof that the physical response fails. A collinear-arm redesign is given at the end; its non-small leading illumination and its control derivatives are explicitly retained. Its Gaussian thickening is strictly star-shaped, while the original thin joining geometry is not; the proof and the limits of this advantage are included.

## 1. Normalization and complete spaces

Fix the original k>0 and d in S^1, and let e be the counterclockwise quarter-turn of d. Coordinates below are in the orthonormal frame (d,e); no change in the incident coefficient is made. Put p(x)=exp(ik d.x), Phi(x,y)=i H_0^(1)(k sqrt((x-y).(x-y)))/4. For real x,y the square root is positive. For complex x in any fixed bounded neighborhood and |y| sufficiently large, take its continuation from real x. It has no zero there and gives the outgoing branch.

Fix L>0. For n in Z, put m=|n| and

    psi_n(r,theta)=(2/k)^m m! J_m(kr) exp(in theta).
    X_a={g=sum_(n in Z) a_n psi_n : sum |a_n| a^|n|<infinity}_R,
    ||g||_(X_a)=sum |a_n| a^|n|.

The subscript R means that complex-valued fields and their complex coefficients form a real Banach space; no condition a_-n=conjugate(a_n) is imposed. All sums contain every integer mode. The coefficient functional used for rank is

    ell_0(g)=a_0=g(0),    ||ell_0||_(X_(2L) -> C)=1.

Let rho=4L and choose K^+ to be the closed complex Euclidean ball of radius 8L+1/k, contained in a slightly larger open ball on which the fields considered are holomorphic. On z=i rho(cos theta,sin theta), the n-th mode has modulus (2/k)^m m! I_m(k rho). The positive series for I_m gives this number at least rho^m. Fourier extraction on that circle therefore gives

    ||g||_(X_(2L)) <= 3 sup_(z in K^+) |g(z)|.                 (1.1)

This avoids every real Bessel zero. The same inequality holds for parameter derivatives of a regular Helmholtz field. Also

    ||(1-P_N)g||_(X_L) <= 2^(-N-1) ||g||_(X_(2L)),           (1.2)

where P_N keeps |n|<=N. A plane wave in direction (cos alpha,sin alpha) has coefficients (ik/2)^m exp(-in alpha)/m! and X_(2L) norm 2 exp(kL)-1.

Take a fixed a>8L+2/k. An admissible central outgoing field w is any outgoing Helmholtz solution in {|x|>a} whose traces are w_a in H^(1/2)(S_a) and v_a=partial_r w in H^(-1/2)(S_a). Define

    M(w)=||w_a||_(H^(1/2)(S_a))+k^(-1)||v_a||_(H^(-1/2)(S_a)).   (1.3)

The traces must be the Cauchy data of that same outgoing solution, rather than independent functions. The exterior Green representation is

    w(y)=int_(S_a) [partial_(nu_z) Phi(y,z) w_a(z)-Phi(y,z)v_a(z)] ds_z.

Hankel asymptotics on the fixed source circle imply, for every fixed integer b>=0,

    |partial_y^beta w(y)| <= C_b |y|^(-1/2) M(w), |beta|<=b, |y|>=2a. (1.4)

Indeed, each z derivative of either kernel on the fixed circle is bounded by C_b |y|^(-1/2); its H^(1/2) or H^(-1/2) circle norm has the same bound, and duality applies to the two terms. This argument also treats source-location/normal derivatives on a fixed central source circle. No local regular input is evaluated at remote material.

Use the C^1 parameter norm max over |alpha|<=1 of the indicated Banach norm, with alpha=0, partial_tau1, partial_tau2. When an operator acts on w, its operator norm uses (1.3).

## 2. A fully specified connected analytic obstacle

Let

    omega_1=(-1/2,sqrt(3)/2), omega_2=(-1/2,-sqrt(3)/2),
    eta=sqrt(3)/2,
    n_1=(-eta,1/2), n_2=(-eta,-1/2),
    t_1=(1/2,eta), t_2=(1/2,-eta).

Thus d-omega_j=-2 eta n_j and reflection in the line with normal n_j takes d to omega_j. Choose lambda=1/4. Fix q>=16 sufficiently large for the cross-block bound in Section 4; it is fixed before R tends to infinity. Set R_1=R, R_2=qR and ell_j=lambda sqrt(R_j/k). Centers are

    y_j(tau_j)=-R_j omega_j+tau_j n_j,
    V=(2qR,0),
    I_j(tau_j)={y_j(tau_j)+t t_j: -ell_j<=t<=ell_j}.

The joining arm is exactly the union of the two straight segments

    B_j(tau)={ (1-s)y_j(tau_j)+s V : 0<=s<=1 }, j=1,2.     (2.1)

Every point on arm j has control velocity (1-s)n_j for tau_j and zero for the other control; the joint V is fixed. There is no unspecified arm motion. For large R and bounded tau, these four segments form a tree: each arm meets its blade only at the blade midpoint, the arms meet at V, and all other intersections are absent. The nonzero vertex angles are bounded away from zero by constants depending on fixed q. The tree lies outside {|x|<c_q R}. Nonincident segments are separated by c_q R away from their vertex neighborhoods; the shortest edge length is of order sqrt(R).

Here is an explicit analytic replacement for an unspecified smoothing operation. Let h_R=k^(-1)(kR)^(-2)>0. For each of the four segments E, use its ordinary positive arclength measure and define

    F_(R,tau)(x)=1/(sqrt(pi)h_R) sum_E int_E exp(-|x-y|^2/h_R^2) ds_y,
    C_(R,tau)={x in R^2: F_(R,tau)(x)>1/4}.                (2.2)

This is a real-analytic function of x and of both real controls. Segment lengths in the arclength factor vary with the controls as prescribed by (2.1). The complete boundary, including both sides, every cap and every junction, is the level F=1/4. No straight open boundary arc is frozen in the final analytic obstacle. The blades I_j are strictly inside C; the field comparison in Section 5 is consequently defined on its whole boundary.

For completeness, the local regular-neighborhood argument for (2.2) can be checked directly. In a vertex chart rescaled by h_R the limiting Gaussian function is a sum over the outgoing rays v_l:

    f(x)=sum_l 1/sqrt(pi) int_0^infinity exp(-|x-tv_l|^2) dt.

On a ray x=r u a summand equals

    f_l(r)=0.5 exp(-r^2(1-b_l^2))(1+erf(b_l r)), b_l=u.v_l.

If b_l<=0 this is strictly decreasing for r>0. If b_l>0 its logarithmic derivative is

    -2(1-b_l^2)r + b_l (2/sqrt(pi)) exp(-(b_l r)^2)/(1+erf(b_l r));

the expression is decreasing, so the summand increases at most once and then decreases, starting at 1/2. In particular, wherever f_l<1/4 its radial derivative is negative. At f=1/4 every summand is below 1/4; hence partial_r f<0. The central vertex region is star-shaped and has no additional level components. In edge charts the limit is exp(-u^2), with nonzero transverse gradient at level 1/4. The finitely many vertex and edge charts fit together as the regular neighborhood of the underlying tree. Gaussian tails from remote edges, with their first derivatives in the scaled charts, tend to zero exponentially. This proves regularity and the same topology for all sufficiently large R, uniformly on the bounded control box. One can use a fixed large vertex-chart radius and the edge charts outside it; this avoids asking for a radial lower bound arbitrarily far along a ray.

Thus C_(R,tau) is nonempty, bounded and connected, with one embedded analytic Jordan boundary and connected exterior. It has positive width comparable to h_R. A crude outer enclosure follows from

    F(x) <=4 sqrt(2) exp(-dist(x,T)^2/(2h_R^2)), T=union E;

on T an incident segment contributes 1/2+o(1) or more. These bounds keep all of C outside K^+ for large R. The construction is a single finite positive-thickness obstacle for each R, not a zero-thickness endpoint.

The particular rate h_R is a geometric choice, not a proved rate of scattering convergence. Any use of a screen approximation for this thickness must still be justified by the whole correction below. The eventual finite R and h_R must be frozen before any P_N limit.

## 3. The exact scalar model and its real-rank margin

Set

    m=eta exp(-i pi/4)/sqrt(2pi) int_(-lambda)^lambda exp(i eta^2 u^2/2) du.

The integral has real part at least 2lambda cos(eta^2 lambda^2/2). Consequently

    |m| >= m_*:=2 eta lambda cos(3/128)/sqrt(2pi)>0.         (3.1)

Here eta^2 lambda^2/2=3/128. Put beta=2k eta=sqrt(3)k. Choose representatives tau_j^0 in [-pi/beta,pi/beta] so that

    A_j(tau_j)=-m exp(i[3kR_j/2-beta tau_j]),
    A_1(tau_1^0)=|m|, A_2(tau_2^0)=i|m|.

The actual physical controls range over the fixed-size box

    Q_R={|tau_j-tau_j^0|<=b}, b=pi/(12beta).               (3.2)

Only the center of this box changes with R; its size does not. For

    g_R(tau,x)=A_1(tau_1)exp(ik omega_1.x)+A_2(tau_2)exp(ik omega_2.x),

the two columns of D_tau(Re ell_0(g_R),Im ell_0(g_R)) are the real vectors associated with -i beta A_j. Their lengths are beta|m|. Their angle differs from pi/2 by at most pi/6 throughout Q_R. The Gram eigenvalues are beta^2|m|^2(1+/-|cos angle|), so

    sigma_min >= gamma_0:=beta m_*/sqrt(2)>0.             (3.3)

This explicitly proves real rank for one specified complex scalar functional. It does not infer scalar rank from independence of the two plane-wave functions. If a complete physical map differs from g_R by at most delta in each first control derivative in X_(2L), its real two-column operator error at ell_0 is at most sqrt(2)delta. Thus delta<=gamma_0/(2sqrt(2)) leaves rank at least gamma_0/2. The value error and derivative error remain separate requirements.

## 4. Complete disconnected-screen comparison, including all repeated scattering

The following derivation is an internal author proof, not a newly accepted fact. It is included because it shows exactly where the connected argument changes scale.

Use unitary Fourier transform on a line and

    ||f||_(H_k^s(R))^2=int_R (k^2+xi^2)^s |fhat(xi)|^2 dxi.

H_k^s(I) has the restriction/quotient norm; tilde H_k^s(I) is the closure of compactly supported smooth functions in the full-line norm. The trace-dual pair is H_k^(1/2)(I) and tilde H_k^(-1/2)(I). For straight intervals the complete outgoing single layer has multiplier i/(2Z(xi)), with Z=sqrt(k^2-xi^2) on |xi|<k and Z=i sqrt(xi^2-k^2) otherwise. The two spectral pieces lie on perpendicular positive rays. Their rotated real part gives

    |<S_I phi,phi>| >=1/(2sqrt(2)) ||phi||_(tilde H_k^(-1/2)(I))^2. (4.1)

The inverse norm is at most 2sqrt(2). The rotation is fixed for the form, not dependent on phi. The precise external statement is Chandler-Wilde--Hewett, *Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens*, arXiv:1407.6863v2, Theorem 1.7, with the spaces defined in its Section 2.1 and the multiplier in Theorem 3.1. It applies only to a relatively open subset of one affine line in R^2 here. Its proof and these hypotheses were read. It gives no corresponding assertion for the tree or for (2.2).

On the line of I_j the infinite-plane density solving S phi=p is

    phi_0j(t)=-2ik eta exp(ik d.y_j) exp(ik(d.t_j)t).

Truncate this function to [-ell_j,ell_j]. It is in the supported negative-half Sobolev space. If a=d.t_j, then |a|=1/2, and the diagonal residual is a fixed constant times

    exp(ik d.y_j+ika t)[T_+(ell_j-t)+T_-(ell_j+t)],
    T_+(v)=int_v^infinity H_0^(1)(ku)exp(ik a u)du,
    T_-(v)=int_v^infinity H_0^(1)(ku)exp(-ik a u)du.       (4.2)

The integrals are Abel outgoing limits. The full-line Fourier multiplier gives the infinite-line identity; Abel truncation and integration by parts justify the difference (4.2). At zero H_0 has only a logarithmic singularity, so T is bounded and T'=O(1+|log v|). At infinity Hankel expansion and integration by parts, using 1+/-a>=1/2, give |T|+|T'|<=C v^(-1/2). Hence

    ||S_jj phi_0j-p_j||_(H_k^1(I_j)) <= C sqrt(log(2+k ell_j)). (4.3)

A length-independent H^1 extension is obtained by reflection over a fixed endpoint strip followed by a fixed cutoff. The endpoint trace is controlled by the same strip H^1 norm. Therefore (4.3) implies the claimed H_k^(1/2) quotient bound. This keeps the endpoint logarithm; no uniform pointwise bound for the total screen field is assumed.

After pulling both segments to fixed parameter intervals, let A_P=(S_ij) act on the product of the two supported spaces, using the Hilbert product norm. On separated segments the kernel and one derivative in each arclength variable are O(D_ij^(-1/2)), where D_ij=|y_i-y_j|. Cutoffs on fixed endpoint strips and duality in the source variable then extension in the target variable give

    ||S_ij|| <= C_k sqrt(ell_i ell_j/D_ij), i!=j.          (4.4)

The same bound holds for each fixed first control derivative. Since D_12 is comparable to qR, (4.4) is at most C_k lambda q^(-1/4). Fix q large enough that the norm of diag(S_11,S_22)^(-1) times the off-diagonal part is at most 1/2. This proves a uniform inverse for A_P and for its first control derivative. Its inverse includes all repeated scattering.

It is essential to estimate the residual of the approximate density, not multiply (4.4) by the growing plane-wave load. For x on the other blade the phase derivative in source arclength has leading value

    k[d.t_j-v_ij.t_j], v_ij=(y_i-y_j)/|y_i-y_j|.

This vanishes only for v_ij=d or v_ij=omega_j. Neither equality holds for the specified distinct centers and finite q. (For the second blade the gap can be of order 1/q, which is allowed because q is fixed.) Uniform nonstationary integration by parts on the length O(sqrt(R)) source interval gives the off-diagonal PO residual, and any fixed target/control derivative, pointwise O_q(R^(-1/2)). Its H_k^(1/2)(I_i) norm is O_q(R^(-1/4)). Thus the complete residual r=A_P phi_0-p satisfies

    ||r||+||partial_tau r|| <= C_q sqrt(log(2+kR)).        (4.5)

For the actual screen density phi=A_P^(-1)p, put z=phi-phi_0. The identities

    z=-A_P^(-1)r,
    partial_tau z=-A_P^(-1)[partial_tau r+(partial_tau A_P)z]

prove the same bound for z and its first control derivatives. No edge term has been deleted.

For x in K^+, the target kernel on I_j and its fixed x/control derivatives have H_k^(1/2) quotient norm at most C sqrt(ell_j/R_j). This follows by its O(R_j^(-1/2)) amplitude and derivative bounds, followed by the same fixed-strip extension. Pairing with (4.5) gives a complete-density output error O_q(R^(-1/4)sqrt(log(2+kR))). Expanding the phase at t=sqrt(R_j/k)u on the fixed u interval gives the displayed g_R and an additional O_q(R^(-1/2)) error. The expansion is uniform on a slightly larger complex neighborhood. Differentiating the translated integral, or using its exact translation law, gives the same first-control estimates. Therefore

    ||s_P[p]-g_R||_(C^1(Q_R;X_(2L)))
        <= C_q (kR)^(-1/4) sqrt(log(2+kR)).               (4.6)

Here s_P is the actual joint two-screen field, not the sum of isolated actual fields.

For w in (1.3), (1.4) gives the complete boundary load and its first control derivatives norm at most C R^(-1/4)M(w). Apply the same actual A_P inverse and target-kernel estimate, including derivatives of the inverse. This gives

    ||s_P[w]||_(C^1(Q_R;X_(2L))) <= C_q (kR)^(-1/2) M(w). (4.7)

Both estimates retain all modes. Fixed source-coordinate/normal derivatives are treated by replacing the incident field by the corresponding derivative in (1.4). An arbitrary central outgoing trace is treated as a whole; there is no finite outgoing-mode cutoff.

For comparison, Hewett--Langdon--Chandler-Wilde, *A frequency-independent boundary element method for scattering by two-dimensional screens and apertures*, arXiv:1401.2786v2, Theorem 4.1, decomposes the exact collinear-screen density into its physical-optics term plus two edge waves with analytic amplitudes bounded by C M(u)k|ks|^(-1/2). Its Lemma 4.5 proves only M(u)<=C(1+kL_screen), under its fixed positive minimum-length hypothesis. The nearby uniform M(u)=O(1) assertion is a conjecture, not the theorem. The derivation above does not use that conjecture.

## 5. Exact full-source equation for the connected correction

Let Gamma=partial C_(R,tau) from (2.2), nu its material-to-fluid normal, and use the fixed mathematical coupling 2k:

    A_Gamma=1/2 I+K_Gamma-i(2k)S_Gamma,
    P_Gamma=D_Gamma-i(2k)S_Gamma.

This coupling is never a physical control. For each fixed positive-thickness smooth obstacle the outgoing Dirichlet solution is represented by -P_Gamma A_Gamma^(-1)f for boundary data -f. The usual uniqueness/Fredholm reasoning is qualitative here; it supplies no uniform R or h_R bound for the inverse. One can instead regard the displayed expression as the actual exterior Dirichlet solution operator if avoiding a particular integral formulation.

Because both blades lie strictly inside C, s_P[p] is an outgoing homogeneous Helmholtz solution on the whole exterior of C. Subtracting the two actual problems gives the exact identity

    E_R[p]:=s_C[p]-s_P[p]
          =-P_Gamma A_Gamma^(-1) r_R[p],
    r_R[p]=Tr_Gamma(p+s_P[p]).                           (5.1)

Likewise, for every admissible central outgoing w,

    E_R[w]:=s_C[w]-s_P[w]
          =-P_Gamma A_Gamma^(-1) r_R[w],
    r_R[w]=Tr_Gamma(w+s_P[w]).                           (5.2)

Only the incident w itself has a central singularity; each scattered correction and their difference are regular near K^+. The identities are whole-obstacle identities: no node Sobolev decomposition, no discarded back wall, and no thin-screen-to-Neumann replacement appears. They are a well-defined replacement for a formal Schur complement at intersecting screens.

Choose any smooth identification of the moving level curves with a reference Gamma over Q_R. Dots in the following formula mean derivatives after this pullback, including the surface measure, normal, target/source location and incident trace:

    dot E=-dot P A^(-1)r
           +P A^(-1) dot A A^(-1)r
           -P A^(-1) dot r.                             (5.3)

For p, dot r includes Tr dot s_P[p] and the moving-trace term V.Gamma grad(p+s_P[p]); for w it includes the corresponding two terms. The actual source derivative is not frozen. These are the derivatives needed for rank, and the middle term in (5.3) is one of the missing estimates.

The complete desired physical primitive would follow, with strict constants, if

    ||E_R[p]||_(C^1(Q_R;X_(2L))) ->0,                    (5.4)
    sup_(M(w)<=1) ||E_R[w]||_(C^1(Q_R;X_(2L))) ->0.       (5.5)

More quantitatively, put d_R equal to the right side of (4.6). If the two first derivatives of E_R[p] are bounded by gamma_0/(4sqrt(2)), and d_R<=gamma_0/(4sqrt(2)), the physical scalar Jacobian has smallest singular value at least gamma_0/2 throughout Q_R. The value error has the independent bound d_R+sup||E_R[p]||. Under (5.5), the complete return constant is

    epsilon_R=C_q(kR)^(-1/2)
              +sup_(M(w)<=1)||E_R[w]||_(C^1(Q_R;X_(2L))). (5.6)

These equations specify the unresolved estimate rather than declare it proved. A nonvanishing physical background could replace (5.4), but then its full derivative from (5.3) must enter the model Jacobian and its smallest singular value must be proved separately.

## 6. A concrete obstruction to the proposed norm proof

Consider the middle portion of the first joining arm,

    J_R={ (1-s)y_1+s V : 1/3<=s<=1/2 }.                 (6.1)

Its length is comparable to R (with q fixed), all its points have distance comparable to R from the origin, and it is at distance at least c_q R from both blades. For the first blade the direction toward J_R is the arm direction; it is neither d nor omega_1. For the second blade it has positive first component and negative second component, in a closed angular interval away from both d and omega_2. The same nonstationary estimate as in Section 4 gives O_q(R^(-1/2)) for each PO field there. Pairing its complete density correction z with the distant target kernel gives

    sup_(J_R) |s_P[p]| <= C_q R^(-1/4)sqrt(log(2+kR))=o(1). (6.2)

The estimate holds on a fixed-width neighborhood of this arm portion, including the two analytic side arcs in Gamma. It is uniform in Q_R. Since |p|=1,

    |r_R[p]|>=1/2 on those arcs,
    ||r_R[p]||_(L^2(Gamma))>=c_q sqrt(R).                (6.3)

For an arclength Fourier definition of H_k^(1/2)(Gamma), its norm is at least sqrt(k) times the L^2 norm, so the same growth holds there. This is a lower bound for the actual extra boundary load, using the complete jointly solved screen field. The arm is not in the geometrical shadow of the two blades on (6.1).

The target-kernel norm also has a concrete lower bound. On either of these arcs, |Phi(0,y)|^2=(1+o(1))/(8pi k|y|). Integration over a length comparable to R gives an L^2 norm bounded below by c_q>0. For the CFIE potential kernel at x=0,

    partial_nu_y Phi(0,y)-i(2k)Phi(0,y)
       =ik(hat y.nu_y-2)Phi(0,y)+O(R^(-3/2)),

whose leading coefficient has modulus at least k. Thus its L^2 norm is also bounded below independently of R. This is also a lower bound for the corresponding potential-operator norm on H_k^(1/2): use the conjugate of this kernel times a smooth cutoff on the middle arm arc as a test density. Its H_k^(1/2) norm is O(1), by its O(R^(-1/2)) amplitude and first arclength derivative and a fixed-strip extension, while the paired integral is at least c_q. In the other direction the full CFIE target kernel has L^2 norm O(1), since the complete boundary has length O(R), is at distance comparable to R and has unit normals; this gives an O(1) potential norm from H_k^(1/2). An assumed uniform inverse, followed only by this unweighted Sobolev estimate and a load of the scale in (6.3), gives no bound better than order sqrt(R) for (5.1). For a general central outgoing load, (1.4) on a length-R arm only yields an O(1) load norm, and the same argument only yields an O(1) return bound, not (5.5). The behavior on the other boundary pieces can increase these coarse load bounds; it cannot create the missing small factor in this norm argument.

The conclusion is about the information in that proof: a large load and a non-small kernel norm do not imply a large paired output, since the exact inverse may create oscillatory cancellations. No lower bound for E_R[p] or E_R[w] is claimed.

There is a second obstruction to a direct reuse of (4.4). In the zero-width tree model take two fixed small arclength windows, one on blade 1 and one on its arm, each a fixed positive distance from their junction. Their separation stays O(1) as R grows. The pulled-back cross kernel converges to the nonzero Hankel kernel between two rays meeting at the fixed limiting angle. Choose small nonnegative test functions on the windows so that the kernel varies by less than half its value at the central pair. Its bilinear pairing is nonzero, while the two Sobolev test norms stay bounded. The corresponding cross-block norm is therefore at least c(q,k)>0. Increasing R or shrinking the material width cannot make this junction interaction tend to zero. It is not an operator between two widely separated components. This test needs no assertion that the whole tree single layer has a uniform inverse.

One positive but insufficient observation survives for the original arm geometry. With b(s)=y_j+s(V-y_j), the phase d.b(s)+|b(s)| increases strictly along each arm. At its starting point its derivative in the arm direction is (d-omega_j).(V-y_j)>0, and its derivative is nondecreasing along a line because the distance function is convex. The minimum is c_q times arm arclength after normalization. Hence a prescribed smooth PO arm density proportional to p has central integral O_q(R^(-1/2)) by integration by parts. This pays only that density, not the actual source in (5.1). The control derivatives of such a PO integral also have this bound, because the bounded affine arm velocities and their arclength derivatives are included. Attempt 1, full Sobolev norms, fails by (6.3). Attempt 2, nonstationarity of a PO density, stops at (5.3), where no bound is available for the complete residual-driven density and its derivative.

## 7. A specific redesign that retains the arm's non-small leading response

Here is a different joining geometry within the two-reflector construction. Extend each blade toward the intersection of its own supporting line with the other blade's supporting line, instead of joining at V. Let

    Z(tau)=((q+1)R/2-(tau_1+tau_2)/(2eta),
            eta(q-1)R+tau_1-tau_2).                     (7.1)

It solves n_j.Z=n_j.y_j. The new tree is the union of the two segments

    J_j^*(tau)=[y_j(tau_j)-ell_j t_j, Z(tau)], j=1,2.    (7.2)

It contains the required blade I_j for large R; the extra part is now a collinear arm. The arm lengths from the blade centers are qR+O(1) for j=1 and R+O(1) for j=2. Every point of the arm is the affine interpolation of the explicitly moving endpoints y_j and Z, so its response to both translations is fixed by (7.1). The two arms form a 120-degree wedge opening toward the central region, not the narrow wedge at V. Gaussian thickening by (2.2), now summing the two distinct full segments in (7.2) once each, gives another complete analytic Jordan obstacle. Double-counting a blade as a separate Gaussian edge would change the width; it is not part of this definition.

The geometry has two useful exact ray checks. Each single reflected direction is parallel to the other arm, so it does not intercept it. The original plane wave reaches each blade without passing through the other arm. For example, in unshifted coordinates the upper arm has y between eta(q-1)R and eta qR, whereas the lower arm has y at most eta(q-1)R; the incident horizontal ray to the upper blade is strictly above the lower arm. The checks persist for bounded controls and the length-sqrt(R) blades. They are geometrical checks, not bounds on diffracted or repeated fields.

The collinear arms cannot be regarded as a small central PO correction. Integrate the infinite-line density -2ik eta p over the full segment J_j^*. Its stationary scaling interval tends to [-lambda,infinity), so its leading coefficient is

    m_tilde=eta exp(-i pi/4)/sqrt(2pi)
              int_(-lambda)^infinity exp(i eta^2 u^2/2)du
           =(1+m)/2.                                  (7.3)

The integral is the outgoing Abel Fresnel value. Its real part is greater than 1/2 for lambda=1/4, as follows from cos(v-pi/4)>0 for 0<=v<=3/128. The arms' additional coefficient is (1-m)/2, a nonzero O(1) quantity, and its control derivative is exactly -i beta times that coefficient times the same phase. It is not a constant background that can be frozen.

For this PO assertion alone, a quantitative passage to the half-infinite Fresnel interval is available. Split the scaled variable at T=(kR)^(1/12). In the part |u|<=T, the cubic phase error is bounded by C (kR)^(-1/2)|u|^3, and its integrated contribution is O((kR)^(-1/6)); the amplitude error is smaller. Beyond T, the exact phase has no second stationary point and its derivative has size bounded below by c min(t/R,1). Integration by parts bounds the exact tail and the Fresnel tail by C/T. The far endpoint term is O(R^(-1/2)). This proves a C^1(K^+) PO remainder O_q((kR)^(-1/12)); endpoint/control velocities from (7.1) are included in the same estimates. It makes no claim about the actual screen density on the joined V.

The scalar model with m replaced by m_tilde has the same rank calculation (3.3), after recalibrating the two base translations. In particular its lower margin is at least beta/(2sqrt(2)). This pays the control derivative of the entire leading collinear-arm response. It does not pay the response of its actual junction, endpoints, back faces or rounded caps.

The remaining obligation for this redesign is a genuine finite-wedge diffraction/resolvent estimate, uniform in the two translations and in the selected positive thickness, proving that the complete source has this model as its local C^1 asymptotic and has a small operator return for all (1.3). A half-infinite-wedge image or ray calculation by itself does not pay truncation at the finite endpoints or the rounded positive-thickness obstacle. The redesign is a new candidate for further work, not a repair declared complete.

There is a rigorous geometric advantage beyond the ray checks. The original thin family (2.2) is not star-shaped for large R. On the two opposite side arcs of each blade, far from the midpoint junction and the endpoints, the outer normals are +/-n_j with exponentially small errors and the side offsets from the supporting line are O(h_R). If z were a star center, the necessary inequalities (x-z).nu(x)>=0 on these four side arcs would force

    |n_j.(z-y_j)|<=C h_R, j=1,2.

Here |z|=O(qR) because a star center is in the domain, so the exponentially small normal errors are harmless. The two strip constraints force |z-Z(tau)|<=C h_R, with Z given by (7.1). But Z is at distance at least cR from the original tree: at tau=0 its distance from the supporting line of B_2 is exactly R/2, it is R from y_2 along the second blade's extension and qR from y_1 along the first, and it is still farther from B_1 for q>=16. Bounded controls do not change this conclusion. The O(h_R) enclosure in Section 2 gives a contradiction.

In contrast, the redesigned Gaussian domain is strictly star-shaped about Z(tau), directly at positive thickness. To prove this, translate Z to zero and divide lengths by h_R. Its two full segments become [0,A_j v_j], with A_j large and fixed unit directions v_j. Along an arbitrary radial direction u, the two Gaussian summands are

    f_j(r)=1/sqrt(pi) int_0^(A_j) exp(-r^2-t^2+2r b_j t)dt,
    b_j=u.v_j.

For the probability density on [0,A_j] proportional to exp(-(t-r b_j)^2), let mu be its mean and Var its variance. Integration by parts gives

    2 Var=1-[(A_j-mu)rho(A_j)+mu rho(0)]<1.

Consequently (log f_j)''=-2+4 b_j^2 Var<0. Also f_j(0)=erf(A_j)/2>1/4 for large R. Wherever f_1(r)+f_2(r)=1/4, each f_j(r)<f_j(0), and strict concavity gives (log f_j)'(r)<0. Therefore the sum has a strictly negative radial derivative at every level-1/4 crossing. It starts above 1/4 and tends to zero, so every radial ray crosses exactly once, with nonzero derivative. The boundary is a smooth analytic radial graph and (x-Z).nu(x)>0 everywhere. This proves the strict star-shaped property without a scattering estimate or a limit to a zero-width screen.

This change removes the original geometric obstruction to trying star-shaped exterior estimates. It does not supply the required uniform constants: on the long sides (x-Z).nu is only O(h_R), and after scaling by R the star-shaped margin is O(h_R/R). The incident loads and their derivatives also grow with arm length. The star-combined machinery discussed in arXiv:1401.2817 is therefore a specific lead to audit, not an inverse bound silently transferred to the present family. One may instead test a fixed small positive h; all geometry above remains valid, but its complete physical asymptotic must then be proved at that thickness rather than obtained from a vanishing-screen assertion.

## 8. Thickness, consumer, and the exact stopping point

For either Gaussian thickening, an isolated endpoint cap has a nonflat limiting shape after rescaling by h_R. Its curvature somewhere is at least c/h_R: a cap turns through a fixed positive angle in arclength O(h_R). Thus the normal tubular radius is at most C h_R. The proposed different reflected zero layers have spacing

    H=pi/(k eta)=2pi/(sqrt(3)k),
    H/h_R=(2pi/sqrt(3))(kR)^2 ->infinity.                (8.1)

A two-sided small normal graph on the thin cap cannot represent that spacing. A separately constructed larger regular neighborhood can still be a valid outer obstacle, but its caps and turns are a new complete source and require their own correction. This is the quantitative conflict, not a prohibition on such a larger construction.

This remote candidate is wholly outside the central complex neighborhood. Adding an arm to a central obstacle crosses that neighborhood and introduces source there; (1.1) then no longer applies to the added source as a regular input on that whole neighborhood. Central attachment remains a distinct full-source/port obligation.

The original consumer is still the exact trace equation

    Tr_(Gamma_outer)[p-P_(Gamma_inner)
                         A_(Gamma_inner)^(-1)Tr_(Gamma_inner)p]=0

on the entire outer connected boundary. E1/E2, even if completed, provide only local illumination and return for this future equation. They do not pay E3/E4 (whole-wall residual, real inverse and compatibility), and no finite scalar rank proves that equation.

The first unproved arrow for the actual family (2.2) is precisely the pair (5.4)--(5.5), with its derivative formula (5.3). The former abstract Schur issue has become a defined complete-obstacle operator acting on an explicitly non-small actual load. Neither an inverse bound nor the required oscillatory cancellations for this family were proved this round. There is no actual non-small output or inverse-growth counterexample in this report.

Recommended next step: pursue a complete local-output estimate for a finite two-ray junction, including endpoint and parameter derivatives; use (7.1)--(7.3) if the collinear-arm geometry makes that estimate more accessible. A norm-only proof using the long-arm load should not be repeated. Fix the finite physical configuration only after the local-output and return margins have both been earned.

## 9. Source and search ledger

- TASK.md, current PROBLEM.md and expert_guidance/GUIDANCE.md were read in full. The entire 314-line original_connected_illumination_construction.md was read in two untruncated pieces. The C093/C095 positive-interface note was read in full. The historical three-dimensional results are a positive design baseline, not native two-dimensional premises; no new three-dimensional formula is imported here.
- Local memory confirmed that the prior W theorem a1c9940f513ccd0d was accepted and its assignment finished. It is not a predecessor of this construction. Fresh gm_search and fact_search found no verified connected-screen primitive or uniform growing-tree inverse to cite. Irrelevant convex-obstacle facts were not substituted for such an inverse.
- arXiv:1407.6863v2: read local text 35--181, 330--480, 570--668, and 851--874, including exact spaces, spectral multiplier, Theorem 1.7 and proof. The arXiv page confirmed v2 is the current version. This is the external straight-screen result actually used inside the author comparison proof.
- arXiv:1401.2786v2: read the local density decomposition, Theorem 4.1, its proof reduction, and Lemma 4.5/conjecture distinction at 490--585. Its more general diffraction bound is not used as a uniform bound.
- Two Matlas searches (straight-screen coercivity; nonconvex multiple-reflection diffraction) returned irrelevant results rather than the named papers. That is a search miss, not a statement of absence. The primary paper identifiers above were independently confirmed by their arXiv pages.
- A new mechanism-specific primary paper was downloaded once to downloads/1401.2817v1.pdf and extracted once beside it. Its current arXiv version is v1: Hewett, Chandler-Wilde, Langdon and Twigger, *A high frequency boundary element method for scattering by a class of nonconvex obstacles*. Read text 247--301, 350--417, 555--643, and 1685--1745. Its Definition 3.1 requires the concave exterior angles to be right angles plus a visibility condition. Theorem 3.6 retains an inverse/coercivity assumption and a residual diffracted term. The proof constructs a quarter-plane Green function by images and then retains the full boundary current inside the remainder. Section 8 explicitly treats other wedge angles as an extension requiring new work. It does not supply a theorem for the 120-degree joined screen or the degenerating analytic thickness here. This paper is diagnostic background, not a missing estimate asserted as paid.
- No mathematical script, numerical matrix, new actor, external publication, or fact submission was used. The only new shared records are the complete unverified candidate and the sharply delimited norm-method obstruction.
