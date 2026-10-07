# Standalone final author proof candidate

RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra/ultra; effective backend UNKNOWN. No verifier or independent nonauthor result is claimed. This file contains all proof ingredients for FINAL_STATEMENT.md. The original single-plane same-data problem remains UNRESOLVED. The conclusion concerns exact integrated fluxes and explicitly unequal full far fields.

# Technical foundations for the standalone candidate

## F1. Full outgoing radial multipliers

For l>=0 the outgoing radial solution is

    h_l(t)=exp(it) sum_(m=0)^l i^(m-l-1)(l+m)!/[2^m m!(l-m)! t^(m+1)].

Substitution proves t^2h''+2th'+[t^2-l(l+1)]h=0. The regular solution is

    j_l(t)=t^l/(2l+1)!! sum_(s>=0)
       (-1)^s t^(2s)/[2^s s! product_(r=1)^s(2l+2r+1)].

The first two values and the common three-term recurrence identify h_l=j_l+i y_l; their Wronskian is j_l y_l'-j_l' y_l=1/t^2. It is fixed at l=0 and preserved by the recurrence. The terminating formula also proves the outgoing leading term h_l(t)=(-i)^(l+1)exp(it)/t+O(t^-2) at each fixed l.

Here is an all-degree amplitude proof. Put v=t h_l, L=l(l+1), S=v conjugate(v). The radial equation gives

    S'''+4(1-L/t^2)S'+4L S/t^3=0.

The finite formula shows S is an even polynomial in t^-1 with constant1: the paired phases i^(m-n) cancel every odd power. Its coefficients obey

    c_0=1,
    c_(m+1)=(2m+1)(L-m(m+1))c_m/[2(m+1)].

Therefore, for real t>0,

    |h_l(t)|^2=t^-2 W_l(t),
    W_l(t)=sum_(m=0)^l [(l+m)!/(l-m)!] binom(2m,m)/(4t^2)^m.        (F1)

All coefficients are positive. In particular h_l has no positive-real zero,

    -(l+1)/t <= Re(h_l'/h_l)<=-1/t,
    0<Im(h_l'/h_l)=1/W_l(t)<=1.                                   (F2)

On a sphere S_R, the complete outgoing DtN Lambda has multiplier lambda_l=k h_l'(kR)/h_l(kR). Thus |lambda_l|<=(l+1)/R+k, Re lambda_l<=-1/R, and Im lambda_l>0. This proves boundedness H^(1/2)(S_R)->H^(-1/2)(S_R), the full real sign and the imaginary positivity, with no truncation and no interior nonresonance condition.

## F2. Outgoing far fields, uniqueness and continuity

For an outgoing Helmholtz solution outside S_R, expand its trace in complete orthonormal spherical harmonics. The corresponding radial coefficient is its trace coefficient times h_l(kr)/h_l(kR); the incoming solution is excluded by the Sommerfeld condition. Each fixed coefficient of the far field is a nonzero constant times its outgoing radial coefficient. A zero entire far field thus gives zero every coefficient and zero field outside S_R. Real analyticity of constant-coefficient Helmholtz solutions then propagates equality along any connected true fluid domain. This is Rellich uniqueness without an interchange of an infinite-degree limit with r->infinity.

For smooth Cauchy data on S_R, the outgoing representation is

    s(x)=integral_SR [s(y)partial_nu_y Phi_k(x-y)
                         -Phi_k(x-y)partial_nu s(y)]dS_y,
    Phi_k(z)=exp(ik|z|)/(4 pi|z|),  (Delta+k^2)Phi_k=-delta_0.

The separated kernel has a uniform expansion with any fixed number of x derivatives. It gives s(r theta)=exp(ikr)f(theta)/(4 pi r)+O(r^-2), partial_e s=ik(e.theta)exp(ikr)f(theta)/(4 pi r)+O(r^-2), and the analogous second derivative with factor -k^2(e.theta)^2. The angular f is real analytic because its kernel exp(-ik theta.y) is analytic on S2. The far-field map is bounded from the pair H^(1/2) trace/H^(-1/2) normal trace into each fixed angular C^m norm; this follows directly by differentiating the smooth separated kernel under Sobolev duality. In particular, when the normal trace is Lambda applied to the trace, convergence in H^(1/2) trace implies uniform convergence of the complete far field and all fixed angular derivatives.

An outgoing solution with zero complete Dirichlet trace on a bounded smooth obstacle and connected exterior is zero. Indeed the imaginary Green identity on the truncated exterior has no material-wall term and yields k/(16 pi^2) times the squared full far-field norm at infinity. This is zero, so Rellich and connected-domain continuation apply. The same proof with no inner wall gives uniqueness for an entire outgoing Helmholtz solution. Only scattered or plane-annihilated fields, not the total plane field, are used as outgoing fields.

## F3. Exact truncated form, existence and the background Green function

Fix S_R outside all material and let K be a smooth compact material set with connected exterior. Regard an actual zero-Dirichlet total field as an element of

    V_K={u in H1(B_R):u=0 a.e. on K},

by its own-material zero extension. Trace zero makes this a legitimate H1 extension; no homogeneous second-order extension through the solid is asserted. The exterior Dirichlet problem with the original plane is the variational equation

    a(u,v)=ell(v), v in V_K,
    a(u,v)=integral_BR(grad u.grad conj(v)-k^2u conj(v))
                         -<Lambda gamma u,gamma v>,
    ell(v)=<g,gamma v>,  g=(partial_r-Lambda)p on S_R.               (F3)

F1 proves

    Re a(u,u)+(k^2+1)||u||_L2^2 >= ||u||_H1^2.                     (F4)

The shifted form is coercive; the L2 term is a compact perturbation on every closed V_K because all functions lie in the fixed H1(B_R). Fredholm alternative plus F2 gives existence and uniqueness, with no condition on eigenvalues inside K. The same argument with a smooth compactly supported lifting of a prescribed smooth trace on the material boundary gives the outgoing exterior solution for that boundary trace, and bounded dependence on its fixed Sobolev norm.

For a fixed background ball C and y away from C, apply this solution operator to boundary trace -Phi_k(x-y). Call the solution H_C(x,y). Then G_C(x,y)=Phi_k(x-y)+H_C(x,y) is the outgoing Dirichlet Green function in G_C=R3 minus closure C. It has the required unit pole, vanishes on the complete background wall, and includes the whole background response. For x,y in any small compact ball disjoint from C, H_C is smooth with all derivatives bounded. It is also jointly real analytic there: the boundary trace -Phi is analytic in the source parameter y on a separated complex neighborhood, its Taylor series is preserved by the bounded linear solution operator, and the constant-coefficient equation gives uniform interior analytic estimates in x. Equivalently the background ball's complete spherical series gives the same analytic kernel and derivative bounds. Thus every small-radius kernel used below is analytic in its parameters in a fixed C^m norm.

## F4. Precise scaled-block operator estimates and analyticity

Use the Sobolev norm on S2 defined by complete spherical coefficients with weight (1+l(l+1))^(s/2); fix an integer s>=8. The scaled free-space single layer S_t has multiplier i t j_l(t)h_l(t). This follows by projecting the fundamental solution addition formula onto each spherical harmonic, or directly solving its radial jump relation; the jump Wronskian in F1 fixes the factor it and at t=0 the value is1/(2l+1).

There is a uniform analytic factorization on a sufficiently small complex disk:

    i t j_l(t)h_l(t)=(2l+1)^(-1) K_l(t),
    K_l(0)=1,  sup_l |K_l(t)-1|<=C|t|.                            (F5)

To see uniformity, write j_l=t^l J_l/(2l+1)!!; its convergent series gives |J_l-1|<=exp(|t|^2/6)-1. Reverse the finite h_l polynomial:

    h_l(t)=-i(2l-1)!!t^(-l-1)exp(it) H_l(t),
    H_l(t)=sum_(r=0)^l [2^r l!(2l-r)!/((l-r)!r!(2l)!)](-it)^r.

Each bracket is at most1/r!, so |H_l(t)-1|<=exp(|t|)-1. Consequently K_l=J_l exp(it)H_l obeys(F5), uniformly in l. Cauchy's estimate on a fixed smaller complex disk bounds every derivative uniformly in l. Thus S_t is an operator-valued analytic map H^s->H^(s+1), and its inverse is analytic and uniformly bounded H^(s+1)->H^s for |t| small.

For a smooth kernel K(omega,eta), its integral operator maps H^s to H^(s+1) with norm bounded by a constant times its uniform omega derivatives through order s+1 (an L2 bound in eta suffices): differentiate under the integral, apply Cauchy-Schwarz, and use the integer Sobolev norm. All background and inter-satellite kernels below lie in a fixed separated analytic neighborhood, so these bounds and all needed parameter derivatives are uniform. The scaled block operator on (H^s)^N to(H^(s+1))^N is diagonal S_(kr_i) plus blocks r_j times such smooth kernels. After multiplying by the uniformly bounded diagonal inverse it is I+T(r), with ||T(r)||<=C sum_j|r_j|. Its Neumann inverse is analytic in all radii for this norm less than1/2. The regular exciting fields and every fixed spatial jet are analytic there by the same smooth-kernel bounds. This is the actual feedback operator, not a free-density or truncated multipole model.

The wall tensor's extension through zero radius requires one further cancellation. In the exact spherical trace q_i=r_i^-1 A_i+smooth degree1 terms+..., the potentially singular tangential derivative of its constant part is zero. The putative degree0/degree1 constant contribution to the integrated Q is odd, and the putative pressure constant has integral of e.omega equal0. All remaining terms are analytic and divisible by r_i. Therefore Q_total(a,t)/a is genuinely C1, indeed real analytic, at a=0. This establishes the derivative required by the IFT, not just a pointwise remainder estimate.

## F5. Partial Dirichlet smooth recovery for finite balls

Let K_0 be a finite union of mutually separated closed balls inside B_R. If u in H1(B_R) is zero inside K_0, it can be approximated strongly in H1 by functions smooth on closure B_R and zero on a neighborhood of K_0. Here is a direct construction. For small delta, choose smooth radial flows in disjoint collars of the individual balls which enlarge every radius by delta and are the identity near S_R. Their diffeomorphism Phi_delta converges to the identity in C1. The function u_delta=u composed with Phi_delta^(-1) is zero in the enlarged balls and tends to u in H1. Strong continuity for a general H1 function follows first for smooth functions by the chain rule, then by density and the uniform composition bounds. Extend u_delta across the fixed outer sphere with an H1 extension on a fixed collar and mollify at scale much smaller than delta. The mollification is smooth on closure B_R and still zero on balls enlarged by delta/2. A diagonal sequence proves the assertion without imposing any zero condition at S_R.

If the ball radii vary continuously x_n->x, each fixed approximant just constructed also vanishes on the varying balls for all sufficiently large n. Multiplying by the logarithmic tube cutoff later in the proof then supplies recovery functions in the true connected-obstacle Dirichlet spaces. This is the precise density step needed for Mosco convergence; no trace theorem on a vanishing tube or on a nonsmooth limiting curve is invoked.

## F6. Orientation and the integration conventions

On a material wall nu always points from material into fluid. On the boundary of a bounded artificial enclosure n is its ordinary outward normal. Hence the outward normal of enclosure-minus-material at its inner physical wall is -nu, and Green's imaginary identity gives outer flux minus complete material flux=0. If the enclosure has multiple boundary components, all carry their usual outward orientations and all are integrated. Fields are never analytically continued through their own material, and all complete physical wall sources remain present despite the useful H1 zero extensions.


# Complete sphere calculations

## P2. Plane-annihilating derivative and exact whole-wall flux

For a real constant vector e define P_e=partial_e-ik(e.d) and V_e=P_e U. The equation has constant coefficients, so V_e is Helmholtz in the true exterior. P_e p=0 exactly, and differentiation of the full outgoing representation gives

    V_e(r theta)=exp(ikr) ik[e.(theta-d)]f(theta)/(4 pi r)+O(r^-2).

This plane annihilation is the only special-incidence step. For a generic Herglotz incidence P_e p is not zero, and the following pure outgoing positivity is unavailable.

On a physical wall U=0, so grad U=nu q. Write a_e=e.nu and e_T=e-a_e nu. The boundary Helmholtz equation in signed normal coordinates is partial_nu^2 U+H q=0 because U has identically zero tangential trace. Differentiating grad U along the normal and using the mixed tangential-normal derivative yields

    V_e=a_e q,
    partial_nu V_e=e_T.grad_Gamma q-H a_e q-ik(e.d)q.

Thus Im(conj(V_e)partial_nu V_e) is exactly the integrand defining Q. Green's identity in the exterior truncated at a sphere gives

    Q_boundary(D)(e)=lim_R integral_SR Im(conj(V_e)partial_r V_e)
      =k^3/(16 pi^2) integral_S2 [e.(theta-d)]^2 |f(theta)|^2.

For nonempty D, f is not identically zero. Indeed zero far field gives s=0 by Rellich and connected-exterior continuation, whereas the nowhere-zero p cannot have zero whole-wall trace. A nonzero continuous f is nonzero on an open angular patch, which cannot lie in the zero set of the nonconstant linear function e.(theta-d). This proves strict positivity for e nonzero. It uses the whole actual far field, not a finite angular sum.

Summing over an orthonormal basis cancels the tangent phase term because sum_i nu_i (e_i)_T=0. Consequently

    trace Q=-k integral_boundary(D) (d.nu)|q|^2
       =k^3/(8 pi^2) integral_S2 (1-theta.d)|f(theta)|^2.

This is the standard pressure identity, not new terminal information.


## P4. Exact small-sphere realization with background feedback

Fix a nonempty background ball C=B_b(0) and any fixed z outside its closure. Take rho>0 so that closure B_(3rho)(z) avoids C and k rho<1/4. Let G_C(x,y)=Phi_k(x-y)+H_C(x,y) be the outgoing Dirichlet Green function for the exterior of C, with Phi_k=exp(ik|x-y|)/(4 pi|x-y|). It has (Delta+k^2)G_C=-delta_y and vanishes on boundary C. For this spherical background its construction is explicit: expand the smooth source trace -Phi_k(x-y) on r=b into spherical harmonics and extend each coefficient by h_l^(1)(kr)/h_l^(1)(kb). The denominator has no positive-real zero, since j_l and y_l have nonzero Wronskian. For x,y in a fixed compact subset of B_(3rho)(z), H_C is smooth with all derivatives bounded; convergence with derivatives follows from separation from the background sphere and the large-degree geometric factor. Thus this step requires no inverse at an interior Dirichlet resonance of C.

Write the correction caused by the added sphere as

    U_a(x)=U_C(x)-a integral_S2 G_C(x,z+a eta) tau_a(eta) dS_eta.

Its complete Dirichlet condition on x=z+a omega is

    (S_(ka)+a H_a)tau_a=U_C(z+a omega),

where S_t has kernel exp(it|omega-eta|)/(4 pi|omega-eta|), and H_a has kernel H_C(z+a omega,z+a eta). The spherical harmonic eigenvalue of S_t in degree l is

    i t j_l(t) h_l^(1)(t).

For 0<t<t_0 sufficiently small these eigenvalues are bounded above and below in absolute value by fixed positive multiples of 1/(2l+1), uniformly in l. This follows directly from the convergent small-argument series: j_l(t)=t^l/(2l+1)!! times a factor between 1-c t^2 and 1+c t^2, and y_l(t)=-(2l-1)!! t^(-l-1) times a factor uniformly bounded above and away from zero. Therefore S_t is uniformly invertible from H^s(S2) to H^(s+1)(S2), with inverse in the reverse direction, for every fixed s. H_a is a uniformly smoothing operator because its kernel is uniformly smooth.

It follows that a S_t^(-1)H_a has norm at most C_s a on H^s. Choose a positive finite a so small that this is less than 1/2. The Neumann series gives a unique tau_a with uniformly bounded H^s norm, for every fixed s. No guessed inverse or ignored resonance is used: the small satellite radius is deliberately chosen in this explicit invertibility range, while the full original class remains unchanged.

Separate the free singular layer from the regular background response by defining

    v_a(x)=U_C(x)-a integral_S2 H_C(x,z+a eta)tau_a(eta)dS_eta.

Then v_a solves Helmholtz on B_(2rho)(z) and, for every fixed m,

    ||v_a-U_C||_(C^m(B_(2rho)(z))) <= C_m a.

The remaining free-space layer is outgoing and produces the exact spherical Dirichlet response to v_a. The displayed U_a vanishes on BOTH entire physical spheres and is p plus outgoing at infinity. The disjoint spheres have connected exterior. Exterior Dirichlet uniqueness identifies U_a with the actual original-plane solution for C union B_a(z). Thus every feedback between the two spheres, not only a first reflection, is retained by the convergent equation for tau_a.


## P5. Complete normal-trace expansion and all-mode remainder

Set A=v_a(z), g=grad v_a(z), T=D^2 v_a(z), so tr T=-k^2 A. Write t=ka. The regular Helmholtz expansion of v_a about z has complete spherical harmonic degrees. For each degree the exact normal derivative multiplier of the total spherical Dirichlet response is

    k[j_l'(t)-j_l(t)h_l'(t)/h_l(t)]=-i/(k a^2 h_l(t)).

The l=0 term is A exp(-it)/a. The l=1 term is 3 exp(-it)/(1-it) g.omega. If T_0=T+(k^2 A/3)I is trace free, the l=2 term is

    (5a/2) exp(-it)/(1-it-t^2/3) T_0[omega,omega].

Expanding these rational analytic factors at a=0 gives

    q_a(omega)=A/a-ik A+3g.omega
        +a[(5/2)T[omega,omega]+(k^2/3)A]+r_a(omega),
    ||r_a||_(C^1(S2))<=C a^2.                                      (1)

Here is the whole-tail justification. Fix the radius rho above. The coefficients of the regular field on its sphere are uniformly bounded in every H^s, because v_a is uniformly smooth there. Dividing by j_l(k rho), using the positive small-argument bound, and applying the displayed exact normal multiplier bounds the degree-l normal coefficient by

    C (2l+1) a^(l-1) rho^(-l) times its regular coefficient at rho.

For l>=3, factor out a^2 rho^(-3); the remaining geometric factor (a/rho)^(l-3), together with any fixed polynomial degree weights needed for C^1 embedding on S2, is summable uniformly for a<rho/2. This proves the C^1 O(a^2) remainder in (1), including EVERY omitted mode. The l=0,1,2 remainders obey the same order directly. No finite sum is asserted equal to the full physical trace.


## P6. Exact leading coefficient of the local Gram

On the satellite sphere nu=omega, dS=a^2 dOmega, and grad_Gamma=a^(-1)grad_S2. Therefore

    Q_ball(e)=a integral_S2 (e.omega) Im(conj(q_a)e_T.grad_S2 q_a)
               -k(e.d)a^2 integral_S2 (e.omega)|q_a|^2.

Insert (1). The putative order-one term from the degree-zero/degree-one cross term is odd and integrates to zero. The degree-one self term has real integral and contributes no imaginary part. In the leading nonzero phase term, only the degree-zero/degree-two cross term survives. Using

    integral omega_i omega_j=4 pi delta_ij/3,
    integral omega_i omega_j omega_l omega_m
       =4 pi(delta_ij delta_lm+delta_il delta_jm+delta_im delta_jl)/15,

one obtains

    phase term=4 pi a Im[conj(A)(T[e,e]-|e|^2 tr(T)/3)]+O(a^2).

Since tr(T)=-k^2 A, its trace contribution has zero imaginary part. The pressure term is

    -8 pi k a(e.d) Re[conj(A)(g.e)]+O(a^2).

Every error is O(a^2): in the phase term the largest omitted cross product is a times O(a^-1) times O(a^2); the pressure term follows similarly after the odd leading constant vanishes. The uniformly bounded jets of v_a give constants independent of small a. Thus

    Q_ball(e)=4 pi a Im[conj(A)(T[e,e]-2ik(e.d)(g.e))]+O(a^2)
       =4 pi a Im[conj(v_a(z))P_e^2 v_a(z)]+O(a^2).

Replacing v_a by U_C incurs only O(a^2), by calculation P4. This proves the complete local expansion used in the connected construction below. The exact rational script sphere_moment_check.py independently checks the universal tensor coefficients, odd cancellations and symmetry of the degree-one self term, with 126 checks. Its actual output is SPHERE_MOMENT_CHECK.json. This algebra check is not presented as verification of the analytic remainder.


## P7. A finite actual geometry with negative local flux

The nonempty background ball has f_C not identically zero. Choose theta distinct from both d and -d with f_C(theta) nonzero. Such a theta exists because nonzero continuous f_C is nonzero on an open patch. Choose e perpendicular to d with e.theta nonzero, for example the nonzero transverse projection of theta.

Differentiated outgoing asymptotics give, for z=R theta,

    P_e^2 U_C=P_e^2 s_C
       =-k^2[e.(theta-d)]^2 exp(ikR)f_C(theta)/(4 pi R)+O(R^-2).

Multiplying by conj(U_C)=conj(p)+O(R^-1) shows

    c_e(R):=Im[conj(U_C(R theta))P_e^2U_C(R theta)]
      =-k^2[e.(theta-d)]^2
         Im[exp(ikR(1-d.theta))f_C(theta)]/(4 pi R)+O(R^-2).

Write f_C(theta)=|f_C(theta)| exp(i phi). Since 1-d.theta>0, choose

    R_m=(pi/2-phi+2 pi m)/(k(1-d.theta)).

For all sufficiently large integers m, R_m is positive, z=R_m theta is a finite exterior point, and c_e(R_m)<0. FIX one such m. This is a finite-center choice; no geometry is sent to infinity in the conclusion.

Now calculation P6 supplies a finite constant C_z with

    |Q_ball(e)-4 pi a c_e(R_m)|<=C_z a^2

for every sufficiently small a>0. Choose a positive finite a satisfying all calculations P4 and P5 bounds, disjointness, and C_z a<-2 pi c_e(R_m) (if C_z=0 only the other bounds are needed). Then Q_ball(e)<0. The background is a fixed actual ball, the satellite has positive radius, both complete walls are sound soft, and the incident wave remains exactly the original coefficient-one p. This proves failure of universal componentwise positivity for this physical quadratic flux; it is an auxiliary negative-sign test, not a claim of equal data.


# Connected exact-zero-tensor construction

## Construction of the finite connected example

This construction uses the exact original k,d,unit plane throughout. Foundations F1-F6 and calculations P2,P4-P7 above supply its complete analytic prerequisites within this SAME file. No old project theorem, prior verdict or external unproved carrying file is a mathematical premise.

## 1. Exact identities and the satellite expansion

For any actual smooth obstacle, V_e=P_eU, P_e=partial_e-ik(e.d), is outgoing because P_e p=0. Its complete wall data are

    V_e=(e.nu)q,
    partial_nu V_e=e_T.grad_Gamma q-H(e.nu)q-ik(e.d)q.

Green's identity consequently expresses Q_Gamma as the imaginary flux of V_e. On an enclosure B of an entire material cluster, disjoint from other material,

    Q_cluster(e)=integral_boundary(B) Im(conj(V_e)partial_n V_e).       (1)

Every connected component of boundary(B) has its actual outward orientation. For a whole obstacle, the same quantity is k^3/(16 pi^2) times the full angular integral of [e.(theta-d)]^2|f(theta)|^2, strictly positive for e nonzero and nonempty obstacle. Positivity at infinity does not give positivity on B.

Let C be a fixed background ball and let U_C be its actual original-plane field. At a fixed exterior point z add a small sphere of radius r. The exact outgoing Dirichlet Green representation with G_C=Phi+H_C gives the scaled sphere equation

    (S_(kr)+r H_r)tau=U_C(z+r omega),

where S_t has degree-l eigenvalue i t j_l(t)h_l(t), uniformly comparable to 1/(2l+1) for small t. Its inverse and the smooth feedback kernel give a regular exciting field v_r=U_C+O(r) in every fixed C^m neighborhood of z. This is an exact convergent Neumann equation including feedback from C.

Writing A=v_r(z), g=grad v_r(z), T=D^2v_r(z), the COMPLETE actual normal trace satisfies

    q_r=A/r-ikA+3g.omega
           +r[(5/2)T[omega,omega]+(k^2/3)A]+O_(C1)(r^2).            (2)

The l>=3 tail is O_(C1)(r^2), not set to zero: compare regular coefficients on a fixed radius rho with the exact derivative multiplier -i/(k r^2 h_l(kr)); the bound C(2l+1)r^(l-1)rho^(-l) gives a convergent geometric tail. Also tr T=-k^2 A. Exact spherical moments then give

    Q_sphere(e)=r e^T M(z)e+O(r^2),
    M_ij(z)=4 pi Im[conj(U_C(z))P_iP_jU_C(z)],                     (3)

where P_i=partial_(b_i)-ik(d.b_i) for any orthonormal basis b_i. M is real symmetric. The 126 rational checks in sphere_moment_check.py verify the coefficient algebra, while the preceding trace and feedback estimates supply its all-mode analytic remainder.

For finitely many distinct fixed satellite centers z_l, the exact block single-layer equation is obtained by summing all terms r_m G_C(x,z_m+r_m eta). The diagonal blocks are S_(kr_l), and all other blocks have smooth kernels multiplied by r_m. Its inverse is a uniformly convergent block Neumann series for sufficiently small radii. In particular all satellite feedback is retained. The solutions, exciting jets and outgoing far fields depend real analytically on the radii near zero after scaling the densities; the apparent singularity in each q_l is r_l^-1 times an analytic function, and each Q_l has a removable analytic extension with Q_l=O(r_l). Thus, uniformly when the positive t_l range in a fixed compact set,

    Q_active(a,t)=a sum_l t_l M(z_l)+O(a^2),  r_l=a t_l,            (4)

with a real-analytic extension of Q_active/a to a=0. The term O(a^2) includes all inter-satellite and background interactions.

## 2. Six independent physical angular tensors

Choose orthonormal b_1,b_2,d and use their coordinates only to describe vectors; no incident scaling or extra wave is introduced. Set

    theta_1=b1, theta_2=-b1, theta_3=b2, theta_4=-b2,
    theta_5=(2b1+2b2+d)/3, theta_6=-d,
    v_i=theta_i-d, A_i=v_i v_i^T.

Each theta_i has unit length and differs from d. In coordinates b1,b2,d, the v_i are

    (1,0,-1), (-1,0,-1), (0,1,-1), (0,-1,-1),
    (2/3,2/3,-2/3), (0,0,-2).

Vectorizing a symmetric matrix in the order 11,22,33,12,13,23, the matrix with columns A_i has determinant 64/9. The standard-library Fraction computation tensor_rank_check.py proves this exact determinant and checks all theta_i are on S2. Therefore the A_i form a basis of Sym(3,R).

Choose C to be a sufficiently small positive-radius ball centered at0 so that f_C(theta_i) is nonzero for every i. This choice is justified uniformly by the same scaled layer equation with no background: for the unit plane, tau_b=1+O(b) and

    f_C(theta)=-b integral_S2 exp(-ikb theta.eta)tau_b(eta)deta
             =-4 pi b+O(b^2)

uniformly in theta. Hence a sufficiently small finite b>0 gives |f_C(theta)|>=2 pi b for all theta. C is only a legal countertest geometry, not an imposed restriction on the original problem.

Differentiating the complete outgoing expansion gives, at z=R theta_i,

    M(z)=-k^2 R^-1 Im[exp(ikR(1-d.theta_i))f_C(theta_i)] A_i
                       +O(R^-2).                                  (5)

For each i choose two sequences of finite radii tending to infinity, one with the displayed imaginary part equal to -|f_C(theta_i)| and one with it equal to +|f_C(theta_i)|. Explicitly they solve kR(1-d.theta_i)+arg f_C(theta_i)=-pi/2 or +pi/2 modulo2pi. After selecting a sufficiently large finite pair of indices, define centers z_i^+,z_i^- and positive normalizations

    c_i^plus=k^2|f_C(theta_i)|/|z_i^plus|,
    c_i^minus=k^2|f_C(theta_i)|/|z_i^minus|,
    B_i^plus=M(z_i^plus)/c_i^plus,
    B_i^minus=M(z_i^minus)/c_i^minus.

Then B_i^plus is arbitrarily close to A_i and B_i^minus arbitrarily close to -A_i. All twelve centers are distinct and outside C. The two on one ray have a positive fixed separation; later radii are chosen much smaller than every such separation. Take the finite indices so large that the plus columns are independent and

    x^0=-(B^plus)^(-1) sum_i B_i^minus

has all six components positive, for example between1/2 and3/2. This is possible by continuity from the limiting matrices A and -A, where x^0=(1,...,1). Also arrange |U_C(z_i^plus/minus)|>1/2 using U_C=p+O(1/R).

## 3. Exact nonlinear zero for twelve finite physical balls

Fix all chosen centers. Give the minus balls radii a/c_i^minus and the plus balls radii a x_i/c_i^plus. For x near x^0 these are positive. The exact physical symmetric tensor divided by a is a real-analytic map F(a,x) into Sym(3,R), by Section1, and

    F(0,x)=sum_i x_i B_i^plus+sum_i B_i^minus,
    F(0,x^0)=0,
    D_x F(0,x^0)=B^plus,

with invertible derivative. The real finite-dimensional implicit-function theorem therefore gives x(a)=x^0+O(a) with F(a,x(a))=0 for every sufficiently small a>0. All balls have positive finite radii and mutually separated closures disjoint from C. This is an exact solution of SIX tensor equations with complete physical multiple scattering, not a finite-mode far-field solution.

For clarity, the implicit-function theorem used here states: a continuously differentiable map F from a neighborhood of (0,x0) in R times R6 to R6, satisfying F(0,x0)=0 and having invertible x derivative, has a unique continuously differentiable local solution x(a). The real-analytic dependence above supplies its hypotheses.

## 4. Full complex far field does not match

The complete block layer representation yields

    f_(C+balls)-f_C
       =-4 pi a sum_l t_l^0 U_C(z_l) G_C^infinity(theta,z_l)+O(a^2), (6)

in every fixed angular C^m norm, where t_l^0 is the positive weight at x^0. The finite sum on the right is NOT identically zero. Otherwise the outgoing field

    H(x)=sum_l t_l^0 U_C(z_l)G_C(x,z_l)

would have zero far field, hence vanish in the unbounded exterior by Rellich. The punctured domain G_C minus the finite centers is connected, so analytic continuation would make H zero throughout it. At each z_l its singular part is t_l^0 U_C(z_l)/(4 pi|x-z_l|), nonzero because t_l^0>0 and U_C(z_l) is nonzero. All other terms are smooth there. This is a contradiction. Consequently there is an observation direction where the leading coefficient in (6) is nonzero, and the exact full far-field difference is nonzero for all sufficiently small positive a. FIX one such finite a from now on.

Let x_* = x(a), and now write F_0(x) for the UNDIVIDED exact tensor of the twelve-ball obstacle at this fixed a. Its derivative at x_* is invertible because D_xF(a,x(a)) remains invertible and multiplication by a is nonzero. The exact full far-field difference is continuous in x and nonzero at x_*. Shrink a parameter ball X=closure B_delta(x_*) so that all radii stay positive, all separations persist, and the full far-field difference has norm at least some gamma>0 on X.

## 5. A smooth connected material family approaching the balls

Construct a smooth embedded arc L which passes through the twelve centers, is straight in a neighborhood containing each maximum-radius ball for x in X, has endpoints inside the first and last balls, and avoids C and all nonincident ball neighborhoods. This can be done sequentially in R3: join the prescribed straight segments by polygonal arcs avoiding the finite existing arcs and balls, perturb to remove intersections, and smooth only away from the straight segments. The resulting compact arc has positive tubular radius away from its ball neighborhoods and positive distance from C.

For epsilon>0 small, thicken the connecting parts to radius epsilon and join them smoothly to the balls. An explicit local construction is available on each straight segment through a ball. If s is longitudinal distance from its center and r_i(x) is its radius, replace the sphere's squared cross-sectional radius r_i(x)^2-s^2 by a smooth maximum with epsilon^2, equal to the first argument whenever it is >=2epsilon^2 and equal to epsilon^2 whenever the first argument is <=epsilon^2/2. Choose the smooth maximum to lie above both arguments and below their maximum plus Cepsilon^2. It is positive and smooth. Thus the original ball is retained, the sphere is unchanged off a radius-O(epsilon) neighborhood of the arc, and the new neck joins a cylindrical tube smoothly. Use the ordinary normal-tube coordinates on the curved connecting pieces. Their radius is epsilon, so no self-intersection occurs for small epsilon. At the two end balls retain the outer spherical caps, giving a closed smooth boundary.

Call the resulting connected open solid A_epsilon(x), and the original disjoint ball union A_0(x). Then, uniformly for x in X,

    A_0(x) subset A_epsilon(x)
       subset A_0(x) union N_(Cepsilon)(L),                        (7)

and A_epsilon(x) depends continuously, in fact smoothly, on x for fixed epsilon. It is a chain of balls joined by nonbranching handles and is diffeomorphic to an open3ball. Its closure is disjoint from C. Both its own exterior and the exterior of C union A_epsilon(x) are connected: the new solid has a connected spherical boundary and no enclosed cavity; a path in its exterior can be detoured around the disjoint ball C in a collar of boundary C, which is connected and separated from the new solid.

Choose a fixed bounded smooth enclosure B of the maximum ball union and L, with closure B disjoint from C and boundary B at positive distance from that compact set. A smooth cutoff and a regular superlevel component provide such an enclosure; all boundary components are used. For every small epsilon and x in X it contains closure A_epsilon(x). No field is evaluated in its own solid by this construction.

## 6. The shrinking curve has vanishing H1 cutoff cost

Let r(x)=dist(x,L). In a sufficiently small tubular neighborhood, the volume of a radius-r shell is bounded by C(length(L) r+r^2)dr, including endpoints. Put rho_epsilon=sqrt(epsilon) after choosing a fixed length unit and small enough epsilon. Define a Lipschitz function eta_epsilon which equals0 for r<=Cepsilon, equals1 for r>=rho_epsilon, and is affine in log r between those radii. Then

    ||1-eta_epsilon||_L2 ->0,
    integral |grad eta_epsilon|^2
       <= C length(L)/log(rho_epsilon/(Cepsilon))+o(1) ->0.          (8)

This follows by directly integrating [r log(rho_epsilon/(Cepsilon))]^-2 against the shell bound. It is the precise zero-H1-capacity calculation for this fixed smooth curve; a bare assertion that tube volume vanishes would be insufficient.

For every fixed smooth bounded function v on a surrounding ball, eta_epsilon v converges to v in H1. For arbitrary H1 v one first approximates by smooth functions and then chooses the approximation index slowly as epsilon decreases. Thus the absence of a uniform H1 multiplier bound for eta_epsilon is not assumed.

## 7. Uniform physical scattering convergence without a resonance exclusion

Choose an outer sphere S_R enclosing C, B and all geometries. On the fixed Hilbert space H1(B_R), let

    V_K={u in H1(B_R): u=0 a.e. on the closed material K},

where each physical exterior field is extended by0 through its own smooth material. This is a legitimate H1 extension because its full Dirichlet trace is0; second derivatives may carry the actual wall source and are not treated as homogeneous in the material.

Let Lambda be the exact outgoing DtN on S_R. In spherical degree l its multiplier is lambda_l=k h_l'(kR)/h_l(kR). It is a bounded map H^(1/2) to H^(-1/2), has Re(lambda_l)<0 and Im(lambda_l)>0. For completeness the real sign follows from

    |h_l(t)|^2=t^-2 sum_(m=0)^l [(l+m)!/(l-m)!]
                           [binom(2m,m)/4^m] t^(-2m),

whose coefficients are positive, so d(log|h_l|)/dt<0. The imaginary sign is the Wronskian identity Im(h_l'/h_l)=1/(t^2|h_l(t)|^2)>0. These full multipliers have O(l+1) growth; no interior eigenvalue inverse is involved.

Use the single bounded sesquilinear form

    a(u,v)=integral_BR [grad u.grad conj(v)-k^2u conj(v)]
                          -<Lambda gamma u,gamma v>.

It has the UNIFORM Garding bound

    Re a(u,u)+(k^2+1)||u||_L2^2 >= ||u||_H1^2.                     (9)

The total-field affine forcing is fixed as

    ell(v)=<g,gamma v>,   g=(partial_r-Lambda)p on S_R.             (10)

No incident term has been dropped. The physical total field is the unique u_K in V_K satisfying a(u_K,v)=ell(v) for every v in V_K. Existence follows from (9), compact H1-to-L2 embedding on the fixed ball and Fredholm alternative. Uniqueness follows by taking imaginary parts for the homogeneous problem: every outgoing spherical trace coefficient vanishes, hence the extended outgoing field is zero by Rellich and continuation in the connected actual exterior. This holds at all positive k, including every interior material resonance.

We prove the needed convergence directly. Suppose epsilon_n->0 and x_n->x in X. Let K_n=closure(C union A_epsilon_n(x_n)) and K_0=closure(C union A_0(x)). The spaces V_Kn converge in the following two precise senses.

(i) If u_n in V_Kn converges weakly in H1 to u, then u=0 inside every limiting ball and C: each compact subset of these interiors lies in K_n eventually, by continuous radii and (7). Thus u is in V_K0.

(ii) For every u in V_K0 there are u_n in V_Kn converging strongly in H1. Indeed the smooth boundaries of the fixed limiting balls and C give smooth H1 approximants vanishing on neighborhoods of their closures. For each fixed such approximant, x_n->x ensures that it already vanishes on the varying balls eventually. Multiply by eta_epsilon_n from (8) to make it vanish on all added tubes. A diagonal choice of the smooth approximant gives strong H1 recovery. Outer traces are unrestricted, and the cutoffs are identically1 near S_R. This proves Mosco convergence with an explicit Dirichlet recovery construction, rather than borrowing a Neumann-domain theorem.

Uniform boundedness of the physical solutions follows by contradiction. If ||u_n||_H1=N_n->infinity, set w_n=u_n/N_n. A subsequence converges weakly in H1 and strongly in L2 to w. Property(i) puts w in V_K0. Testing the normalized equations against the strong recovery sequence for each v in V_K0 gives a(w,v)=0. Uniqueness yields w=0. But a(w_n,w_n)=ell(w_n)/N_n->0 and ||w_n||_L2->0, so (9) contradicts ||w_n||_H1=1. Hence the norms are uniformly bounded.

The same weak-limit and recovery argument identifies every limit with u_0, the actual field for C union A_0(x). To upgrade to strong H1 convergence, choose a recovery v_n->u_0 in V_Kn and set z_n=u_n-v_n. Then z_n is weakly0 in H1 and strongly0 in L2, and

    a(z_n,z_n)=ell(z_n)-a(v_n,z_n)->0.

Apply (9) to obtain z_n->0 in H1. Thus u_n->u_0 strongly in H1(B_R), using only zero extension, actual exterior uniqueness and the full outgoing boundary operator.

On a fixed neighborhood of boundary B all these fields solve homogeneous Helmholtz, and there is no material there. Interior elliptic estimates therefore upgrade the convergence to C^m for every fixed m. Their full far fields converge uniformly as well: the outgoing continuation from S_R is bounded from its H^(1/2) trace to every angular C^m norm, by the complete spherical expansion (or its smooth separated Green kernel). Uniformity over x in compact X follows from the sequential argument just given and compactness of X. Thus, defining Q_epsilon(x) by the exact artificial-boundary formula (1),

    sup_(x in X) ||Q_epsilon(x)-Q_0(x)|| ->0,                      (11)
    sup_(x in X) ||f_(C+A_epsilon(x))-f_(C+A_0(x))|| ->0.           (12)

For fixed epsilon the same variational argument under smooth changes of radii proves continuity in x. The Q_epsilon integrals include ALL effects of the real tube walls: identity(1) equals the complete physical-wall flux for each epsilon>0. No tube wall or cap has been discarded.

## 8. Exact root after connecting, with full data still different

At the twelve-ball root x_*, write J=DQ_0(x_*), an invertible real6-by6 matrix. Choose delta>0 small enough that X=closure B_delta(x_*) retains all the properties in Section4 and

    |x-J^(-1)Q_0(x)-x_*|<=delta/2 for every x in X.

This follows from differentiability and the derivative being J. By (11), fix a sufficiently small but POSITIVE finite epsilon so that

    sup_X |J^(-1)(Q_epsilon-Q_0)|<=delta/2.

The continuous map T_epsilon(x)=x-J^(-1)Q_epsilon(x) sends the closed six-dimensional ball X into itself. Brouwer's fixed-point theorem gives x_epsilon in X with T_epsilon(x_epsilon)=x_epsilon, hence Q_epsilon(x_epsilon)=0 exactly. The standard theorem used here is precisely that a continuous self-map of a nonempty compact convex Euclidean ball has a fixed point.

Make epsilon still smaller if needed so that (12) is less than gamma/2. Then the exact full far-field difference from C is at least gamma/2 and is nonzero at every x in X, in particular at x_epsilon. Let A=A_epsilon(x_epsilon). Its tube thickness and all its bulge radii are positive, its centers finite, its wall smooth, and it is connected and diffeomorphic to a ball. These are final physical objects, not the singular limiting curve or disconnected limit.

For U1=U_C, P_eU1 solves Helmholtz throughout B, so its complete flux across boundary B is zero. For U2 the same flux is Q_boundaryA[U2](e)=0 by the exact root. Their individual Cauchy traces on boundary B are nevertheless not equal: if they were, exterior continuation through the common actual region and the outgoing condition would force the far fields equal, contrary to the established lower bound. The common BACKGROUND GEOMETRY remains C in both members, but its actual normal density need not agree for this deliberately unmatched pair. No claim that it does has been used.

Finally C and A are separated smooth solids with connected complement and no bounded common-fluid pockets. Thus the filled union is exactly closure C union closure A, and closure A is the only connected filled component on which material differs. This proves every claim in ZERO_TENSOR_STATEMENT.md while retaining the precise one-active-component topology.

## 9. Source context, proof limits, and reproducibility

Native search_arxiv_theorems was actually called for the local Gram, bounded zero-domain background, small-sphere expansion, far-field monotonicity and thin-tube/capacity claims. The saved raw results did not supply a theorem closing these exact steps. After web fallback, Menegatti–Rondi, Stability for the acoustic scattering problem for sound-hard scatterers, arXiv:1301.6996, was downloaded into this assigned folder and extracted; its Mosco definitions, Lemma2.14 and FULL Proposition2.15 proof were read. Proposition2.15 concerns compact Neumann scatterers in a fixed ball, connected limiting and approximating exteriors, H1-domain Mosco convergence (or the stated boundary-space variant), and a uniform Lp Sobolev inequality for some p>2; it concludes strong local L2 convergence of their actual Neumann scattering solutions. Its proof normalizes an allegedly unbounded sequence and uses outgoing uniqueness to contradict unit limiting norm.

That theorem is NOT imported as a sound-soft or tube theorem: its H1 spaces permit nonzero traces and its uniform Sobolev hypothesis is a separate issue. Our Section7 instead uses genuine H1 zero extensions in a fixed ambient ball, proves both Mosco conditions from (7)-(8), and derives its own uniform inverse from (9). The public paper contributed the normalization/uniqueness method only. Its URL is https://arxiv.org/abs/1301.6996; local PDF and extracted text are in downloads/. No source result with unverified or changed hypotheses is a premise.

The finite-dimensional inverse/fixed-point theorems, elementary spherical harmonic identities and elementary Sobolev density/compactness are stated with their required forms above. No empirical trace, floating-point solve, finite angular matching, external paid API, runtime change or verifier call occurs. Run tensor_rank_check.py and sphere_moment_check.py with the authorized installed interpreter to reproduce the exact algebraic checks; all analytic and topology steps remain in this author proof for independent audit.

This is an exact finite-dimensional-flux counterattack, NOT an original equal-data counterpair. The first original physical arrow still missing is a nonautomatic restriction on the COMPLETE coupled Cauchy data at a hypothetical same-data active component. Six quadratic fluxes, even all at once and on one connected physical component, cannot replace those data. Original UNRESOLVED.


# Main diagnostic theorem

## Statement

# Exact vanishing derivative-flux tensor for one connected unmatched physical addition

Author candidate. RH_MODE=RETHLAS_ONLY; gpt-6-astra/ultra requested; effective backend UNKNOWN. This is a diagnostic counterattack requested by the lead after the independent first calculation. It is not an independent nonauthor review and has no verifier result.

Fix the ORIGINAL k>0 and d in S2 and the SAME coefficient-one plane p(x)=exp(ik d.x). For an actual field U, define on a complete smooth material wall Gamma, with material-to-fluid normal nu and q=partial_nu U,

    Q_Gamma[U](e)=integral_Gamma [(e.nu)e_T.Im(conj(q)grad_Gamma q)
                                 -k(e.d)(e.nu)|q|^2] dS,
    e_T=e-(e.nu)nu, e in R3.

There exist two bounded open sets C,A with mutually disjoint closures, both with C-infinity one-sided boundary, with C a nonempty ball and A connected and diffeomorphic to a ball, such that the original-admissible pair

    D1=C,       D2=C union A

has the following properties for its ACTUAL original-plane fields U1,U2:

1. The ENTIRE symmetric quadratic tensor on the complete added wall vanishes exactly:

       Q_boundary(A)[U2](e)=0 for every real e.

2. The full complex far fields are different: f_D2 is not identically f_D1. In particular the complete Cauchy data on any enclosing smooth surface separating A from C are not equal.

3. There is a fixed smooth artificial enclosure B of closure A whose closure avoids C. All of its boundary components are retained, and

       integral_boundary(B) Im(conj(P_e U2)partial_n(P_e U2))
       =integral_boundary(B) Im(conj(P_e U1)partial_n(P_e U1))=0,
       P_e=partial_e-ik(e.d),

   for every real e. The equality is only of these integrated fluxes, not of either Cauchy trace.

4. The filled union of D1,D2 has exactly one connected component on which material differs, namely closure A; the unchanged background closure C remains a separate complete physical component. All fields retain their complete actual feedback from both objects. No interior resonance inverse, freely specified complex density, auxiliary incidence, partial wall, or finite-mode equality is used.

Every radius and every joining-tube thickness in the final constructed obstacle is strictly positive, and all centers are finite. Degenerate limits are only proof devices used to select a finite geometry. No numerical parameter tuple or numerical scattering certificate is claimed.

The theorem refutes sufficiency of the six local derivative-flux conditions for matching and prevents a componentwise positivity replacement for full Cauchy data. It does NOT refute an assertion with the actual same-data hypothesis, does NOT construct an original counterpair, and does NOT exclude the remaining same-data structures. Evidence axis AUTHOR_PROOF_PENDING_REVIEW; terminal axis DIAGNOSTIC; original A/B UNRESOLVED.


## Proof conclusion

Foundations F1-F6 justify all outgoing maps, full harmonic bounds, analytic feedback and partial Dirichlet recovery. Calculations P2 and P4-P7 establish the precise physical local tensor and its full remainder. Construction Sections1-8 choose finite positive geometries, solve the exact six equations before and after connecting tubes, and prove the complete far fields unequal. These prove the stated diagnostic theorem only. No complete original equal-data pair or original full-class uniqueness theorem follows.
