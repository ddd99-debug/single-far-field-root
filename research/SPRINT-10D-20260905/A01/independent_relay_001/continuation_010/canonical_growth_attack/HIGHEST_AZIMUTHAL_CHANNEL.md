# The actual highest azimuthal channel is independent of every higher gauge correction

New bounded private derivation. The first result uses only the exact
canonical M33/M47/M48 fields and recursion. The convergence and growth
tests later in this file explicitly assume the complete analytic-gauge
family with those same jets. No verdict label is a mathematical premise.

## 1. Actual coefficients, not an abstract replacement forcing

Write u=theta_z, s=sqrt(1-u^2), z=exp(i phi), and Psi=s z. Parameter
order is denoted n; the small physical parameter is epsilon. For a
function on the real sphere use its Fourier modes in phi. The statement
about support is intrinsic; formulas in u are used away from the poles.
All original fields and graph coefficients are smooth at the poles.

Keep exactly

    U_0=j_1(r)Psi,
    U_1=W_p-U_0,
    U_2=Z=v_2+Z^s,
    U_3=T=v_3+T^s,
    rho_(R,1)=f_R, rho_(R,2)=g_R, rho_(R,3)=h_R.

The full frozen seed gives these Fourier support bounds:

    supp_phi U_0={1},
    supp_phi U_1 subset {0,1,2},
    supp_phi U_2 subset {-1,1,3},
    supp_phi U_3 subset {-2,-1,0,1,2,3,4},
    supp_phi f_R subset {-1,1},
    supp_phi g_R subset [-2,2],
    supp_phi h_R subset [-3,3].

In particular g_R=h_R^(2)+f_R+f_R^2/R, and the actual cubic coefficient
is h_R=eta_R+2 f_R g_R/R-c_R f_R^3, c_R=(8/R^2-1)/6. These are the
interpolation coefficients; dropping either displayed extra term would
change the channel studied here. The direct construction has eta_b=0,
and the earlier quadratic construction has h_b^(2)=0.

For n>=4, the exact canonical rule has

    rho_(b,n)=0,
    rho_(a,n) in span_R{1,theta_x^2-theta_y^2,2theta_x theta_y,
                                      2theta_x theta_z,2theta_y theta_z}.

Thus its Fourier support is contained in [-2,2], regardless of n.
This uses the actual canonical choice, not a general finite-order
existence theorem with freedom to choose higher graphs differently.

## 2. Filtration and complete absence of higher-gauge contamination

For every n>=0,

    supp_phi U_n subset [1-n,1+n].                              (2.1)

Proof: it holds for the seed. In the degree-n boundary Taylor load,
each term is a radial derivative of U_j times graph factors
rho_(R,k_1)...rho_(R,k_p), with j+sum k_i=n. The field has upper
Fourier degree at most j+1; each graph factor has upper degree at
most k_i. The sum is at most n+1. The lower bound is the same
calculation with 1-j and -k_i. A new graph term kappa_R Psi rho_(R,n)
satisfies the same bounds. Spherical projection and radial Cramer
interpolation preserve the azimuthal order m, so induction proves (2.1).

Moreover equality m=n+1 in a product is possible only when EVERY
factor attains its own upper bound. If any graph factor has index
k>=4, its upper Fourier degree is at most two, strictly below k.
Its product cannot contribute to m=n+1. The new degree-n graph term
also has degree at most three for n>=4 and cannot contribute.

Consequently the whole sequence of highest field modes m=n+1 is
independent of ALL graph coefficients rho_(a,k) with k>=4. This
includes their indirect use inside later loads: lower highest field
modes have the same property by the same induction. There is no
neglected convolution from a lower azimuthal mode, and no finite
angular cutoff in this statement.

The real rank-five controls remain important for the other channels.
They do not enter the channel identified here at any order.

## 3. Exact closed recurrence for this actual channel

Define the full latitude amplitudes by

    [U_n]_(m=n+1)=z^(n+1) H_n(r,u),
    [rho_(R,j)]_(m=j)=z^j b_(R,j)(u),  j=1,2,3.

Put B_R(w,u)=b_(R,1)w+b_(R,2)w^2+b_(R,3)w^3. H_0=j_1(r)s.
The coefficient extraction identities for the complete canonical
boundary equations become exactly

    sum_(n>=0) w^n H_n(R+B_R(w,u),u)=0                         (3.1)

as a formal identity, at both R=a,b. Each coefficient of (3.1) is a
finite Taylor expression; (3.1) does not initially assume convergence.
Equivalently, for every n>=1,

    H_n(R,u)=-sum_(j=0)^(n-1) sum_(p=1)^(n-j)
           [partial_r^p H_j(R,u)/p!]
                         [w^(n-j)] B_R(w,u)^p.                (3.2)

The seed equations already supply n=1,2,3, and (3.2) supplies the
actual later canonical channel with no higher unknown graph functions.

The cubic profiles in (3.1) are explicit in terms of actual fixed
lower coefficients. If e_R is the m=2 amplitude of h_R^(2), then

    b_(R,2)=e_R+b_(R,1)^2/R,
    b_(R,3)=2 b_(R,1)b_(R,2)/R-c_R b_(R,1)^3.                  (3.3)

The m=3 amplitude of eta_R is zero, since eta_R is quadratic.
On the outer sphere e_b=0, so

    b_(b,2)=b_(b,1)^2/b,
    b_(b,3)=(b^2+4)b_(b,1)^3/(6 b^2).                         (3.4)

On the inner sphere e_a is the fixed M47 quadratic correction and is
retained in (3.3). These formulas do not approximate any latitude
amplitude by its leading exponential carrier.

For example the COMPLETE order-four boundary value is

    H_4(R)=-b_1 H_3'-b_2 H_2'-b_3 H_1'
      -(b_1^2/2)H_2''-b_1 b_2 H_1''
      -(b_1 b_3+b_2^2/2)H_0''
      -(b_1^3/6)H_1'''-(b_1^2 b_2/2)H_0'''
      -(b_1^4/24)H_0''''.                                    (3.5)

Here all derivatives are radial at the same R and every b_j is its
full function b_(R,j)(u). No rho_(R,4) term survives in this mode.
This is a finite exact computation, not a numerical truncation.

For n>=1 set m=n+1. Use the normalized complex harmonic

    Y_lm=N_lm P_l^m(u) exp(i m phi),
    N_lm=sqrt((2l+1)(l-m)!/[4 pi (l+m)!]),

with the Condon--Shortley associated Legendre convention. Let
F_(R,n,l) be the exact degree-l coefficient of the right-hand side
of (3.2) times exp(i m phi), obtained by full spherical integration.
For every l>=m, the actual radial coefficients are

    alpha_(n,l,m)=[F_(a,n,l)y_l(b)-F_(b,n,l)y_l(a)]/Delta_l,
    beta_(n,l,m)=[j_l(a)F_(b,n,l)-j_l(b)F_(a,n,l)]/Delta_l,
    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).                          (3.6)

All l>=m>=2 are nonresonant. The associated radial solution reconstructs
H_n by summing all l>=m, not only the smallest degree l=m. The regular
coefficient alpha here is that of the TOTAL field; the outgoing
coefficient is d=-i beta and the incident coefficient is alpha-d.
The real-basis degree vector norm in C_n(T) is unchanged by the unitary
change to this complex harmonic basis.

Thus (3.2),(3.6) give a concrete exact new channel on which to attempt
the root's mixed-order lower bound. They remove the unknown higher
five-dimensional gauge but do not remove radial cancellation or
the infinite l sum.

## 4. Conditional convergent diagonal and genuine complex-rotation limit

Assume now the complete analytic canonical local family has been
constructed, with the exact jets just used. Choose the radial pullback
of that construction. Its material field has an expansion

    W(epsilon,r,u,z)=sum_n epsilon^n W_n(r,u,z)

analytic into every fixed C^k norm on the closed reference annulus.
For a smaller parameter radius rho>0, Cauchy's estimate gives
||W_n||_(C^k)<=M_k rho^(-n). Finite chain rules and (2.1) show that
W_n has the same support [1-n,1+n]. Its latitude Fourier coefficients
therefore satisfy the same geometric bound, with every fixed derivative
on each closed latitude interval contained in (-1,1).

For epsilon nonzero put z=w/epsilon. On any compact annulus
0<w_min<=|w|<=w_max<rho, the Laurent series for

    z^(-1) W(epsilon,r,u,z)

converges normally for sufficiently small epsilon and tends, with
all fixed reference/latitude derivatives, to

    D_mat(w,r,u)=sum_n w^n [W_n]_(m=n+1)(r,u).                  (4.1)

Here is the whole-series estimate. Write m=n+1-d with 0<=d<=2n.
A summand after scaling is w^n (epsilon/w)^d times its Fourier
coefficient. The d=0 sum is dominated by sum (|w|/rho)^n. The sum
of d>=1 terms is bounded by the same convergent sum times
|epsilon/w|/(1-|epsilon/w|), and hence tends uniformly to zero.
Derivatives use the C^k coefficient bounds and only polynomial factors
in n and d, still summable on strict compact subdisks. Formula (4.1)
extends holomorphically through w=0 by its series.

This justifies an actual diagonal limit of the full analytic field's
azimuthal continuation. It does not evaluate an unconstructed physical
field at a complex point, and does not discard an uncontrolled tail.

For a pullback radial displacement
chi_a(r)d_a(epsilon,theta)+chi_b(r)d_b(epsilon,theta), its scaled
diagonal limit is exactly

    r+chi_a(r)B_a(w,u)+chi_b(r)B_b(w,u).                        (4.2)

Every beta_k(epsilon) q_k term with beta_k=O(epsilon^4) contributes
only O(epsilon^2) on the scaling z=w/epsilon. The limit (4.1) has
zero values at both reference endpoints, because the original
material field has zero whole trace at every order.

On a fixed band where the pullback is the identity, D_mat equals the
physical diagonal D(w,r,u)=sum H_n(r,u)w^n. There it satisfies the exact
generating PDE

    D_rr+(2/r)D_r+D
      +(1/r^2){partial_u[(1-u^2)D_u]
                      -(w partial_w+1)^2 D/(1-u^2)}=0.         (4.3)

This follows termwise from the degree m=n+1 Helmholtz equation and the
normal convergence with derivatives. The formal boundary identity
(3.1) and the convergent material zero traces describe its boundary
condition; evaluating a merely smooth material function at a complex
radius is not needed or asserted.

## 5. What a common entire radius would force on this actual diagonal

Let alpha_(n,l,m) be the actual coefficients in (3.6) and the other
canonical modes, E_l=(2l+1)!!. Suppose a common positive global entire
parameter radius exists. By the mixed-jet criterion, for every T>0
and each fixed sufficiently small rho>0 there is M_T such that

    sup_l T^l ||alpha_(n,l,.)/E_l||_2 <= M_T rho^(-n).           (5.1)

The finite low coefficients are included here; the actual canonical
jets make every seminorm finite. For the highest azimuthal part of the
REGULAR standing field, write

    H_n^reg(r,u) exp(i(n+1)phi)
       =sum_(l>=n+1) alpha_(n,l,n+1)j_l(r)Y_(l,n+1).

At a fixed real radius r and a fixed number of spatial derivatives,
the regular Bessel series and harmonic derivative estimates imply
|j_l(r)Y_lm| <= C_k (l+1)^p r^l/E_l, with a fixed harmless change in
the geometric constant for derivatives. Combining this with (5.1),
for arbitrary sufficiently large T yields

    ||H_n^reg||_(C^k latitude)
       <= C_(T,k) rho^(-n) (n+1)^p (C_k r/T)^(n+1).            (5.2)

The geometric tail l>=n+1 was summed in full. Taking nth roots and
then letting T tend to infinity proves

    limsup_n ||H_n^reg||^(1/n)=0.                              (5.3)

Therefore the actual regular highest-channel generating function must
be ENTIRE in w on every fixed spatial compact if there is any common
positive entire-incident radius. This is a necessary condition, not
a converse for the other angular channels.

In particular a positive finite convergence radius for

    sum_n [alpha_(n,n+1,n+1)/E_(n+1)] w^n                     (5.4)

would imply inf_T R(T)=0. This is the exact normalized diagonal in
the proposed lower-bound test. More generally a nonzero nth-root
limsup on any l_n>=c n gives the same conclusion. No such lower
bound for the actual coefficients has been obtained in this note.

The outgoing highest channel has a different estimate. From the exact
regular-test Cauchy bounds on a parameter circle, suppose

    |d_(n,l,m)|<=C rho^(-n)(l+1)^p M^l/E_l.

For fixed r>M, the full Hankel bound gives

    ||H_n^out(r,.)|| <= C rho^(-n)(n+1)^p (M/r)^(n+1),

after summing every l>=n+1. Thus its diagonal is known analytic at
least for |w|<rho r/M; it need not be entire in w. A singularity of
the actual TOTAL diagonal inside that certified outgoing disk would
therefore certify a singularity of the regular diagonal and force
zero common entire radius. A singularity outside the outgoing disk,
or a complex zero of the cubic radial parametrization alone, proves
neither assertion.

## 6. Precise outcome and the still unresolved coefficient

The unconditional new reduction is the closed actual recurrence
(3.2),(3.6), including the explicit fourth-order full load (3.5).
It removes every unknown higher real gauge coefficient from the
highest azimuthal channel. The analytic-family hypothesis also gives
the rigorous full-series diagonal limit (4.1), its generating equation,
and the necessary entire-in-w condition (5.3).

The unresolved scalar obstruction is still exact:

    F_(a,n,l)y_l(b)-F_(b,n,l)y_l(a),  l>=n+1,

where both F terms contain every product in (3.2). None of the
filtration, the material zero traces, or the existence of a finite
complex zero of B_R(w)+R prevents this numerator from canceling at
the required normalized scale. Even the first positive highest mode
has alpha_(1,l,2)=d_(1,l,2), since that entire m=2 first field is
outgoing; a large total highest mode is not itself a large normalized
standing regular coefficient.

The companion OUTGOING_DIAGONAL_COUNTERTEST.md gives a complete exact
outgoing family with a finite diagonal singularity but supergeometric
normalized regular diagonal and zero incident. It invalidates that
specific shortcut; it is not a replacement for the canonical data and
does not settle their radius. No sign or noncancellation claim is
made from finite-order values. The actual global entire parameter
radius, and the original fixed-plane problem, remain unresolved.
