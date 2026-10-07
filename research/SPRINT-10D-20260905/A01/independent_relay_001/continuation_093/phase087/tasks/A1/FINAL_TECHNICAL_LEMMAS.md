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
