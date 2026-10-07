# Finite actual resonator response, complete-wall error, and preparation cost

Status: complete scoped author candidate for independent verification. This is not the original full-class theorem or a physical counterpair. All constants below may depend on the displayed fixed geometry, k and the prescribed mass, but not on sufficiently small positive epsilon.

Fix the original k>0 and d in S^2 and p(x)=exp(ik x dot d), with coefficient exactly one. Choose a>0 sufficiently small as specified by the full-spectrum proof, b=a+pi/k, h=a+2pi/k, L>h. Put A=B_a(0), B=B_b(0), Omega={a<|x|<b}, and

    phi(x)=sqrt(k)/(2pi) sin(k(|x|-a))/|x|  on a<|x|<h,

extended by zero elsewhere. Fix a smooth radial chi which is zero through a neighborhood of cl B, one near h, and zero near and beyond L. Set V(x)=chi(|x|)x/|x| (zero near the origin), H_sigma(x)=x+sigma V(x), and

    C_hat_epsilon={h<|x|<L:(|x|-h)(L-|x|)(1-x_3/|x|)>epsilon^2}.

For sufficiently small sigma_0>0 these are global diffeomorphisms for |sigma|<=sigma_0. The physical common obstacles used below are C_(epsilon,sigma)=O_epsilon H_sigma(C_hat_epsilon), with one rotation O_epsilon selected below and then held fixed along the detuning path. All actual total fields have the original p and outgoing scattered parts, and vanish on every boundary of A union C. B is a target only for those fields. A union C and B union C have connected exteriors, disjoint smooth components and supports in B_L.

For a total field u let T=u|boundary B, M=int_Omega |u|^2. Norms of traces are complete surface L2 norms. Tilting/rotation and radial changes do not change k or the incident coefficient.

**A. Finite positive geometry beyond the weak response image.** For every m>0 and every sufficiently small positive epsilon, there exist O_epsilon and sigma_m(epsilon) with |sigma_m|<=C epsilon^(1/3) such that the ACTUAL field u_epsilon=U_(A union C_(epsilon,sigma_m)) satisfies

    M=m exactly,  0<||T_epsilon||<=C epsilon^(1/3).

For every fixed enclosing ball its physical zero extension has uniformly bounded H1 norm. On Omega and each sufficiently small fixed outer collar of B contained in a<|x|<h and separated from the shield,

    ||u_epsilon-alpha_epsilon phi||_H1 <= C epsilon^(1/3),
    ||alpha_epsilon|-sqrt(2m)| <= C epsilon^(1/3).

The first norm is taken on the fluid part, and up to A with its homogeneous trace. More globally, before rotating, the pulled-back zero-extended field differs in H1(B_R) by at most C epsilon^(1/3) from alpha_epsilon phi plus the zero-extended actual total field of the filled ball B_L for its corresponding plane. Physical zero extensions converge strongly to these comparison fields, but the same global physical-coordinate rate is NOT asserted. The complete scattered far fields of these A union C responses tend to the filled-ball far field.

In particular take m=int_Omega|U_A|^2. This is positive, and N_A=||U_A|boundary B|| is positive. For all sufficiently small positive epsilon the above finite obstacle has ||T_epsilon||<=N_A/2 and hence ||(u_epsilon-U_A)|boundary B||>=N_A/2, with the SAME mass m and unit incidence. This is a whole-field, finite-response statement, not a chosen modal load.

**B. Actual detuning cost and sensitivity.** The proof defines an exact outgoing scalar Schur function z_epsilon(sigma), its unique real-part zero sigma_r, the far field f_epsilon,sigma of its moment-one outgoing lift, and

    s_epsilon=4pi max_e |f_epsilon,sigma_r(-e)|>0.

Choose e_epsilon attaining the maximum and O_epsilon e_epsilon=d. There is a choice of the mass root in A such that, with t_m=sigma_m-sigma_r,

    c s_epsilon<=t_m<=C s_epsilon,   s_epsilon<=C epsilon^(1/3),
    |sigma_r|<=C epsilon^(2/3).

Along the actual real detuning path sigma from sigma_0 down to sigma_m, the original field is re-solved on the whole current obstacle. M<=m, the full target trace is at most C epsilon^(1/3), and

    int_(sigma_m)^(sigma_0) ||partial_sigma U_(A union C_(epsilon,sigma))||_H1(Omega) d sigma <= C.

The ambient C2 deformation cost of this detuning path is bounded independently of epsilon. At its selected endpoint the actual response derivative satisfies

    ||partial_sigma U||_L2(Omega)>=c/s_epsilon.

On a parameter interval of radius c s_epsilon around that endpoint the H1(Omega) second derivative is bounded by C/s_epsilon^2. Thus the actual Taylor remainder is at most C(delta sigma/s_epsilon)^2 there; no fixed-size linear step is asserted. The full outgoing variational inverse norm at the endpoint is at least c/s_epsilon. Only its cavity-complement inverse is uniform. This path does not purport to create the shield from empty C at bounded cost.

**C. Data-specific positive error at every finite aperture, including real target repair.** There is a fixed small C4 neighborhood of the target sphere, consisting of all real smooth radial graphs Gamma_rho={(b+rho(omega))omega}, enclosing A and staying inside the shield, such that for every selected endpoint in A (and every member of the bounded path in B),

    ||U|Gamma_rho||_L2 >= c exp(-C exp(C'/epsilon))>0.

Constants are uniform over this neighborhood, epsilon and the path. No symmetry of rho is required; the actual shell spectrum is allowed to vary. This is a quantitative full-trace restriction for this implementation. The qualitative simple-shell exclusion and its neighborhood version are old dependencies, not new general uniqueness claims.

**D. Preparation cost and absence of an admissible limit in this implementation.** Every selected common boundary has reach at most C epsilon. Fix any compact smooth reference boundary Sigma_* and consider any ambient C2 flow taking it to one of these common boundaries (if such a flow exists). In fixed physical coordinates put

    I=int (||D V_t||_infinity+||D^2 V_t||_infinity)dt.

Then I >= (1/6) log(c_*/(C epsilon)), with c_*>0 depending only on Sigma_*; a negative right side is harmless. This bound concerns the total preparation/deformation cost, not just the inexpensive detuning in B. For one FIXED prescribed m>0, any sequence of the selected endpoints C_(epsilon,sigma_m(epsilon)) from A with whole trace tending to zero and remaining in the stated small-parameter range must have epsilon->0 by C. These endpoint common solids converge in Hausdorff distance to the closed annulus {h<=r<=L}, whose fluid exterior is disconnected. Their fixed positive cavity mass and signed interface sources survive; there is no original-admissible distinct limiting pair. This particular limit and nonzero-mass assertion does NOT cover arbitrary detuning-path sequences; the whole-path error lower bound in C remains separately asserted.

Scope: the family has fixed distinct A,B, one connected common component, bounded support, fixed k,d and unit plane. It crosses the earlier weak actual-response image but does not produce a controlled near-root or legal zero. D does not prohibit other finite geometries, other target shells, or isolated original pairs. No full original comparison reduction is claimed.
