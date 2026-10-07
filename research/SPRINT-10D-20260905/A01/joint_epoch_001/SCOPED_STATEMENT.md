# Joint A scoped research statement (not original alternative A or B)

Fix k>0 and the original direction d. In dimensionless coordinates y=kx,
let a,b,rho,kappa be the exact degree-0/3 annular constants from frozen C7:

P=(-15+sqrt(160*pi^2-375))/4,
a=-pi+sqrt(pi^2+P), b=a+2*pi, rho=a/b, eta=log(b/a),
kappa=-rho/Re(h_3(b)/h_3(a)).

Use the real normalized zonal basis psi_l=sqrt(2l+1)P_l(omega.d) and the
complex or real sequence Hilbert spaces H^s_sigma with squared norm
sum_(l>=0) (1+l)^(2s) exp(2*sigma*l)|f_l|^2. Let M multiply by P_3,
D_R,D_I be the real and imaginary diagonal parts of h_l(b)/h_l(a), and

L_v=D_I-kappa*v^2*M*D_I*M+v*(D_R*M+kappa*M*D_R).

The following statements are asserted together with their full scoped proofs.

1. For every s in R, sigma>=0 and v>0, L_v:H^s_sigma(real) ->
   H^s_(sigma+eta)(real) is bounded Fredholm of index -3. At C8's transverse
   amplitude v_* it has zero kernel. Let h_* be the entire solution of
   L_(v_*) h_*=F(v_*,theta_*), where
   T_l=i^l sqrt(2l+1)[j_l(b)-h_l(b)j_l(a)/h_l(a)] and
   F(v,theta)=cos(theta)(Im T+kappa*v*M Re T)
                +sin(theta)(-Re T+kappa*v*M Im T).
   Define c_v=(partial_v L_v)h_*-partial_v F and
   c_theta=-partial_theta F at (v_*,theta_*).
   Then (h,alpha,beta) -> L_(v_*)h+alpha*c_v+beta*c_theta is a bounded
   isomorphism H^s_sigma(real) x R^2 -> {g in H^s_(sigma+eta)(real):g_0=0}.
   Constants may depend on s,sigma and the fixed seed. This is a seed
   linear theorem; no moving-geometry inverse estimate follows from it.

2. For any 0<A<B let P_(A,B) be the exact outgoing Dirichlet trace transfer
   between centered spheres A/k and B/k. It is an isomorphism
   H^s_sigma -> H^s_(sigma+log(B/A)). For the reference a,b and nearby
   A,B, put D=P_(A,B)P_(a,b)^(-1), initially on finite sequences, and
   delta=log((A/B)/(a/b)). Its diagonal multiplier satisfies
   d_l=exp((l+1)*delta)(1+o(1)). If delta>0, D and I-D are unbounded on
   every fixed H^s_tau. If delta<0, D is compact and there is no uniform
   bound ||(I-D)g||<=q||g|| with q<1, even for resolved finite polynomials.
   On degrees <=N any such q bound implies
   (N+1)*delta <= log(1+q)+o(1) when delta>0, and
   (N+1)*(-delta) <= -log(1-q)+o(1) when delta<0.
   Here the o(1) is uniform for A,B in a fixed sufficiently small compact
   neighborhood of a,b; the inequalities apply also to varying A_N,B_N.
   In contrast, for real analytic positive radii A(t),B(t) near a,b, put
   eta(t)=log(B(t)/A(t)). After the explicit output identification
   J_t g=(exp(eta(t)*l)g_l)_l from H^s_(sigma+eta(t)) to H^s_sigma,
   J_t P_(A(t),B(t)) and its inverse are bounded operator-valued analytic
   functions of t on a fixed neighborhood. This is a geometry-dependent
   inverse for the diagonal physical block only.

3. Let A(t)=a(1+t), B=b. There is a C-infinity curve r(t) in the Frechet
   space of entire angular functions, flat at t=0 in every H^s_sigma,
   consisting of at most one polynomial harmonic at each nonzero t, such
   that the exact outgoing trace-correction equation
   F_t(f)=P_(A(t),b)f-r(t)=0 has an entire-angular solution f_*(t) which is
   also C-infinity and flat at zero, but the correction using the fixed
   seed inverse fails as follows. At t_n=1/n (n>=10) the nonzero residual
   is supported in degree n^2, and

   ||(I-P_(A(t_n),b)P_(a,b)^(-1))r(t_n)|| / ||r(t_n)||
       >= 2^(n-1)-1.

   The ratio holds in every H^s_sigma. Starting at f=0, undamped Richardson
   correction f <- f+P_(a,b)^(-1)(r-P_(A(t),b)f) therefore diverges at
   each t_n. A spectral cutoff that contains that degree gives the same
   divergence. The residual and all correction fields are exact outgoing
   Helmholtz trace data, not a finite-mode approximation to an asserted
   obstacle collision. The two spheres stay smooth, bounded, strictly
   nested and have connected exteriors. Their radii tend to the frozen
   seed radii as t_n->0. This refutes a fixed-seed correction estimate even
   under flatness in every finite angular width; it does not refute a
   geometry-adapted inverse or the actual C10 residual-specific mechanism.

4. R1–R4 and the analytic-scale addendum hold with their stated scopes:
   sharp diagonal width, fixed-finite-domain flatness of C10's explicit
   approximate traces (including a proved Legendre coefficient bound),
   the diagonal flat-data range counterexample, and the actual-derivative
   Banach correction identity and sufficient convergence criterion. The
   compact right-inverse obstruction requires the full augmented reduced
   derivative to be compact into its actual infinite-dimensional output.
   Repeated full positive width loss cannot preserve positive limiting
   width from a finite initial width. No all-width/nonzero-parameter
   exchange is justified.

5. In addition, the following literal physical residual assertion holds.

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

The tested failure in item 3 is an auxiliary physical trace-correction
problem with freely specified boundary error. It is not the physical
coefficient-one pure-plane map R_p(D_-,Gamma_+) and does not establish either
original terminal alternative. Its use in the campaign is to exclude this
specific correction strategy unless further residual-specific structure is
proved. E1 still needs auxiliary-free global continuation; E2 still needs
vanishing auxiliary incidence and two distinct admissible smooth limits.
