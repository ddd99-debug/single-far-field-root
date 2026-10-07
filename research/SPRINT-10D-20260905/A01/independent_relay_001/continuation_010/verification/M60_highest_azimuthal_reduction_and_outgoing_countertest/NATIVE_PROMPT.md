Run_id: 20260909T022425Z_1de6582d0b78. Statement: # Actual highest-channel reduction and a singularity countertest

This private bounded result has not received an independent fresh check.

For the exact fixed canonical M33/M47/M48 recursion, every total field
coefficient U_n has azimuthal support 1-n<=m<=1+n. Its highest component
m=n+1 is completely independent of every inner five-dimensional graph
correction of order four or higher. It is governed, with all radial and
angular tails retained, by (3.2) and the full nonresonant Cramer formula
(3.6) of HIGHEST_AZIMUTHAL_CHANNEL.md, using only the actual cubic seed's
three highest Fourier profiles. The exact fourth-order load is displayed
in (3.5). The third seed includes all its actual interpolation terms.

Assuming the analytic local family with those same canonical jets, the
whole material field has a normally convergent highest-channel limit
under z=exp(i phi)=w/epsilon after division by z. It satisfies the
generating Helmholtz equation (4.3) on an identity band and has exact
material zero traces. This is justified by a summable estimate on all
lower Fourier modes, not a formal Stokes extrapolation or finite cutoff.

If the canonical regular standing jets have a common positive entire
parameter radius, their highest-channel generating function is entire
in w on each fixed spatial compact. In particular a positive finite
radius of sum alpha_(n,n+1,n+1) w^n/(2n+3)!! would refute that common
entire radius. The actual outgoing diagonal has a separately certified
disk; a total-channel singularity proves something only when separated
from this outgoing contribution.

The explicit analytic outgoing family

    (1,i,0) dot grad_x
       { exp(i sqrt(|x|^2-2epsilon(x_1+i x_2)))
                               /sqrt(|x|^2-2epsilon(x_1+i x_2)) }

on a common real exterior has only modes m=n+1 in its Taylor jets and
a genuine finite singularity in the scaled variable w, yet its incident
field is identically zero and its normalized regular diagonal is
supergeometric. Its complete proof refutes the inference from a total
diagonal singularity alone to failure of entire illumination. This
countertest does not have the canonical seed or two zero boundaries
and makes no assertion against that particular family's Cauchy range.

No actual lower bound on the canonical regular Cramer numerator has
been established. The sign of the common entire parameter radius and
the original fixed-plane uniqueness problem remain unresolved.
. Proof:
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


# Complete accompanying file: OUTGOING_DIAGONAL_COUNTERTEST.md

```text
# A finite highest-channel singularity can come entirely from the outgoing part

This is an exact countertest of a proposed inference, not an example
of the canonical two-boundary field and not an obstacle counterexample.
It shows why a singularity of the total scaled channel must first be
separated from its outgoing contribution.

## 1. Actual analytic outgoing family

Let v=(1,i,0), so v dot v=0 in the complex bilinear product, and put
x_+=x_1+i x_2. On real r=|x|>r_0>0, for complex |epsilon|<r_0/4 define

    R_epsilon(x)=sqrt(r^2-2 epsilon x_+),
    F_epsilon(x)=exp(i R_epsilon(x))/R_epsilon(x),
    S_epsilon(x)=(v dot grad_x)F_epsilon(x).

Choose the branch R_0=r. Since |x_+|<=r on real space,
|2 epsilon x_+/r^2|<1/2 throughout this exterior, so the branch is
holomorphic and nonzero on one common parameter disk. It is the
complex translated fundamental solution with center epsilon v.
Direct differentiation gives (Delta+1)F_epsilon=0 there and therefore
the same equation for S_epsilon. All fields and their fixed spatial
derivatives are holomorphic in epsilon on each compact exterior set.

At infinity,

    R_epsilon=r-epsilon(theta_x+i theta_y)+O(r^(-1)),

with uniformly differentiable remainders on compact parameter disks.
The explicit formula below then shows the outgoing Sommerfeld condition
and a smooth far field. Thus this is an actual common-domain outgoing
family, not merely a formal sum of radial multipoles. Its incident
field can be identically zero for every parameter.

As v dot v=0,

    v dot grad R_epsilon=x_+/R_epsilon,
    S_epsilon=x_+ exp(i R_epsilon)(i R_epsilon-1)/R_epsilon^3.    (1.1)

In particular S_epsilon is O(1/r) at infinity and
(partial_r-i)S_epsilon=O(1/r^2) uniformly in direction.

## 2. Exact jets and their factorial normalization

For any radial function g(r), the null identity v dot v=0 gives

    (v dot grad)^l g(r)=x_+^l [(1/r)d/dr]^l g(r).

This follows inductively: differentiating x_+ introduces v dot v=0,
and differentiating the radial factor introduces x_+/r. With
g(r)=exp(ir)/r=i h_0(r), the spherical Hankel derivative formula is

    [(1/r)d/dr]^l h_0(r)=(-1)^l h_l(r)/r^l.

It follows either inductively from h_l'=h_(l-1)-(l+1)h_l/r and the
three-term recurrence, or directly from the finite Hankel polynomial.
Taylor expansion of the translated field therefore gives

    S_epsilon=sum_(n>=0) epsilon^n S_n,
    S_n(r,theta)= -i Psi^(n+1) h_(n+1)(r)/n!,
    Psi=theta_x+i theta_y.                                   (2.1)

All jets have exactly the highest azimuthal order m=n+1. In a normalized
complex harmonic basis write Y_ll=c_l Psi^l, where

    |c_l|=sqrt((2l+1)/(4 pi (2l)!)) (2l-1)!!.

The phase sign depends on the Condon--Shortley convention and is
irrelevant to the exact magnitude argument. The unique outgoing
coefficient at l=m=n+1 is d_n=-i/[n! c_(n+1)]. Its j/y standing
decomposition has alpha_n=d_n, beta_n=i d_n, and hence incident
coefficient alpha_n-d_n=0 EXACTLY.

Let E_l=(2l+1)!!. The central-binomial estimate, or the elementary
factorial bounds, shows c_l and 1/c_l grow at most polynomially. Thus

    |alpha_n/E_(n+1)| <= C(n+1)^p/[n! E_(n+1)],
    limsup_n |alpha_n/E_(n+1)|^(1/n)=0.                         (2.2)

For an elementary sufficient bound, E_(n+1)>=(n+2)! and
|c_l|^2=(2l+1)binom(2l,l)/(4 pi 4^l), which lies between a positive
constant and C(l+1). Then (2.2) follows immediately. In particular
for every T>0, the corresponding highest-channel C_n(T) has zero
nth-root limsup. There is no incident-radius obstruction at all.

## 3. Yet its exact scaled channel has a finite genuine singularity

Fix u=theta_z in (-1,1), s=sqrt(1-u^2)>0, and set

    theta_x+i theta_y=s z,
    theta_x-i theta_y=s/z,
    z=w/epsilon.

These formulas parametrize a complex latitude of the bilinear sphere.
Equation (1.1) gives the exact expression, independent of epsilon,

    z^(-1)S_epsilon(r,theta(u,z))
      = r s exp(i sqrt(r^2-2 r s w))
             [i sqrt(r^2-2 r s w)-1]/(r^2-2 r s w)^(3/2).       (3.1)

At w_*=r/(2s), the denominator vanishes. As its square-root argument
tends to zero, the numerator tends to -r s, which is nonzero.
Thus (3.1) has a genuine singularity; no estimate or finite truncation
is being used to infer it. Its Taylor series in w has finite radius
|w_*|. This agrees with the complete sum of (2.1), since the n-th
coefficient after dividing by z is

    -i s^(n+1) h_(n+1)(r)/n!.

The factorially large irregular radial factor cancels the factorial
normalization in precisely the way that creates the finite radius.
The regular standing diagonal instead obeys (2.2) and is entire in w;
its outgoing regular completion cancels it exactly in the incident.

Therefore the following implication is false:

    actual total highest-channel diagonal has a finite complex
    singularity => no common globally entire incident radius.

Even an actual analytic outgoing family with the exact azimuthal slope
m=n+1 can exhibit that singularity. The corrected sufficient test must
show the singularity lies within a certified analytic disk of the
outgoing diagonal, or work directly with the irregular-test regular
coefficients and prove their noncancellation.

This family does not have the canonical base j_1 Psi, the canonical
first field, or two zero boundary components. It is not used to infer
anything negative about the particular canonical coefficients. Its
sole role is to refute the stated intermediate implication exactly.

```


# Complete accompanying file: analytic_gauge.md

```text
# Analytic realization of the entire canonical shell jet

Author worker: analytic_gauge, configured GPT-6 Astra / ultra.
RH_MODE=RETHLAS_ONLY. Allowed history: the continuation_010 input and its supplied references, together with fresh work and public primary literature. This is a complete scoped candidate for controller verification; no verifier call is asserted here. The original fixed-plane inverse problem is not claimed solved.

All parameter series use coefficients of \(t^n\), not unscaled derivatives. The wavenumber in this auxiliary theorem is exactly one. Write \(z=\theta_z\), \(\Psi=\theta_x+i\theta_y\), and \(h_l=j_l+i y_l\). The symbols used for graph corrections are separate from \(h_l\).

# Definition: the exact supplied canonical data

## statement

Let \(a<b\) be the first two positive zeros of \(j_1\), let \(\kappa_R=j_1'(R)\), and put

\[
\Omega_0=\{a<|x|<b\},\qquad U_0=j_1(r)\Psi,\qquad p=e^{ix_z},
\qquad \tau={y_1(b)\over y_1(a)}={a^2\kappa_a\over b^2\kappa_b}.
\]

The five real controls are

\[
q_1=1,\quad q_2=\theta_x^2-\theta_y^2,\quad q_3=2\theta_x\theta_y,
\quad q_4=2\theta_x\theta_z,\quad q_5=2\theta_y\theta_z;
\qquad \mathcal Q=\operatorname{span}_{\mathbb R}\{q_1,\ldots,q_5\}.
\]

The following definitions specify the actual seed; in particular the outer cubic graph coefficient is not set to zero.

The supplied canonical first-order field is

\[
 W_p=p+V_p,\qquad U_1=W_p-U_0,
\]

where, in the unnormalized associated-Legendre notation of the supplied construction,

\[
 V_p=\sum_{l\ge0}{X_l h_l(r)\over h_l(a)}P_l(z)
       +\Psi^2\sum_{l\ge2}{Y_l h_l(r)\over h_l(a)}P_l''(z),
\]
\[
 K_R(z)=\sum_{l\ge2}{Y_l h_l(R)\over h_l(a)}P_l''(z),
 \qquad f_R=-{2\operatorname{Re}(\Psi K_R)\over\kappa_R}.
\]

Here \(Y_l=S_l-S_{l+2}\), with \(S=H^{-1}q\in\ell^\infty\) for the exact infinite operator in Sections 4--7 of the full first-order carrying proof; \(X_l=\overline{(BY)_l}-(2l+1)i^l j_l(a)\). The symbols \(H,B,q\) in that sentence are the explicitly defined seed sequence operators, not the spectral matrix used later. The exact whole-sphere identities are

\[
 W_p(R\theta)=-\kappa_R\Psi f_R,
 \qquad U_1(R\theta)=-\kappa_R\Psi f_R.                    \tag{D1}
\]

For a compatible trace pair \(F_a,F_b\), define the canonical interpolation operator \(\mathcal I(F_a,F_b)\) by its total \(j/y\) coefficients

\[
 A_{lm}={F_{a,lm}y_l(b)-F_{b,lm}y_l(a)\over\Delta_l},\qquad
 B_{lm}={j_l(a)F_{b,lm}-j_l(b)F_{a,lm}\over\Delta_l}\quad(l\ne1),
 \qquad \Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
\]
\[
 A_{1m}=0,\qquad B_{1m}=F_{a,1m}/y_1(a).                \tag{D2}
\]

Compatibility means \(P_1F_b=\tau P_1F_a\); \(P_1\) is the complex orthogonal degree-one spherical projection. The field is \(\sum(A_{lm}j_l+B_{lm}y_l)Y_{lm}\). Its entire incident and outgoing parts are respectively \(\sum(A_{lm}+iB_{lm})j_lY_{lm}\) and \(\sum(-iB_{lm})h_lY_{lm}\). This explicitly distinguishes total regular coefficients \(A_{lm}\) from incident coefficients \(A_{lm}+iB_{lm}\).

For order two set \(Q_R^{(2)}=f_R\partial_r W_p(R)\) and write

\[
 P_1(Q_b^{(2)}-\tau Q_a^{(2)})=\delta_+^{(2)}\Psi+\delta_-^{(2)}\bar\Psi.
\]

The coefficient \(\delta_+^{(2)}\) is real. Define

\[
 e_b^{(2)}=0,\qquad e_a^{(2)}={1\over\tau\kappa_a}
 \left\{\delta_+^{(2)}+{5\over4}
 [\delta_-^{(2)}\bar\Psi^2+\overline{\delta_-^{(2)}}\Psi^2]\right\},
\]
\[
 F_R^{(2)}=-Q_R^{(2)}-\kappa_R\Psi e_R^{(2)},\qquad
 U_2=\mathcal I(F_a^{(2)},F_b^{(2)}),\qquad
 g_R=e_R^{(2)}+f_R+f_R^2/R.                              \tag{D3}
\]

For order three define

\[
 Q_R^{(3)}=f_R U_2'(R)+g_R U_1'(R)+\tfrac12 f_R^2U_1''(R),
 \qquad c_R=(8/R^2-1)/6,
\]
\[
 P_1(Q_b^{(3)}-\tau Q_a^{(3)})
 =\delta_+^{(3)}\Psi+\delta_-^{(3)}\bar\Psi+\delta_0^{(3)}z.
\]

Again \(\delta_+^{(3)}\in\mathbb R\). Put

\[
 \eta_b=0,\quad \eta_a={1\over\tau\kappa_a}\left\{
 \delta_+^{(3)}+{5\over4}[\delta_-^{(3)}\bar\Psi^2+
 \overline{\delta_-^{(3)}}\Psi^2]
 +{5\over2}[\delta_0^{(3)}z\bar\Psi+
 \overline{\delta_0^{(3)}}z\Psi]\right\},
\]
\[
 F_R^{(3)}=-Q_R^{(3)}-\kappa_R\Psi\eta_R,\quad
 U_3=\mathcal I(F_a^{(3)},F_b^{(3)}),\quad
 h_R=\eta_R+2f_Rg_R/R-c_R f_R^3.                         \tag{D4}
\]

In particular \(h_b=2f_bg_b/b-c_bf_b^3\), generally nonzero. These are the actual frozen cubic coefficients, not the different endpoint-preserving choice of incident coefficient \(-v_2\).

For \(n\ge4\), let \(\rho_{R,1}=f_R,\rho_{R,2}=g_R,\rho_{R,3}=h_R\). If lower terms have been defined, set

\[
 L_{R,n}=\sum_{j=0}^{n-1}\sum_{s=1}^{n-j}{\partial_r^sU_j(R)\over s!}
 \sum_{\substack{k_1+\cdots+k_s=n-j\\1\le k_i\le n-1}}
 \rho_{R,k_1}\cdots\rho_{R,k_s},                         \tag{D5}
\]
\[
 P_1(L_{b,n}-\tau L_{a,n})=\delta_+\Psi+\delta_-\bar\Psi+\delta_0z,
\]
\[
 \rho_{b,n}=0,\quad
 \rho_{a,n}={1\over\tau\kappa_a}\left\{\delta_+
 +{5\over4}(\delta_-\bar\Psi^2+\bar\delta_-\Psi^2)
 +{5\over2}(\delta_0z\bar\Psi+\bar\delta_0z\Psi)\right\}\in\mathcal Q,
\]
\[
 U_n=\mathcal I(-L_{a,n}-\kappa_a\Psi\rho_{a,n},
                       -L_{b,n}).                       \tag{D6}
\]

These definitions uniquely specify the canonical sequence used below.

## dependencies and justification

The full supplied `CANONICAL_ALL_FINITE_ORDERS_FULL_PROOF.md` is the carrying reference, specifically its first 511 lines, its direct third-order proof at lines 514--932, quadratic proof at lines 1246--1615, and full first-order construction at lines 1620--2091, with executable certificate beginning at line 2094. No verdict in that file is used as a mathematical premise. The independent analytic-first-jet reference supplies the model for the spectral construction; the new gauge and the all-order argument below are derived here.

The needed seed facts are the identities (D1)--(D6), reality and analyticity of the graph coefficients, and smooth Helmholtz extensions of every fixed \(U_n\) to \(r>0\). To make this dependency explicit: the seed finite blocks have two 64-by-64 complex ball inverses of infinity norm below 1000 on the complete root boxes. The all-tail estimates in the supplied proof give 
\(\|H-H_0\|<10^{-200}\), hence \(\|H^{-1}\|<2000\), and
\[
 |S_l|\le C16^l/(2l-3)!!+30l\,{8^{2l-3}\over(2l-5)!!(2l-3)!!}\|S\|_\infty.
\]
They imply \(|X_l|+|Y_l|\le CA^l/l!\). The first-order series and all its derivatives therefore converge on every compact annulus in \(r>0\), and (D1) holds also at the two zeros of \(\Psi\), without division by \(\Psi\).

The exact supplied Arb code was extracted without algorithmic changes into `analytic_gauge_seed_replay.py` and rerun with the installed authorized interpreter, at 768 bits. Its fresh JSON and stdout are `logs/relay001/continuation_010/analytic_gauge_seed_replay.json` and `.log`. It passed both finite-block inverses, both root isolations, and the displayed tail constants. This rerun does not replace the written infinite-tail argument.

For higher orders the elementary finite-azimuth angular algebra of functions \(\Psi^mF(z)\) or \(\bar\Psi^{-m}F(z)\), with entire amplitudes of finite exponential type, is closed under finite products and conjugation. Its spherical coefficients have bounds \(CA^l/l!\). The radial estimates
\[
 |h_l(r)|\le (2l-1)!!r^{-l-1}e^{r^2/(l+1)},\quad
 |j_l(r)|\le {r^l\over(2l+1)!!}e^{r^2/(2(2l+3))}
\]
and the determinant lower bound \(\Delta_l\ge (b/a)^l/[8a(2l+1)]\) for sufficiently large \(l\) yield \(|A_{lm}|\le CA^l\) and \(|B_{lm}|\le CA^l/(l!)^2\) in (D2). Thus every fixed interpolated coefficient is a genuine smooth field throughout \(r>0\), with an entire regular incident part and an outgoing remainder. The finite exceptional degrees are covered by the nonvanishing proof below. The constants here may depend on the order \(n\); no convergence in \(n\) is imported.

The second-order identity following from (D3) is exactly
\[
 U_2(R)+f_RU_1'(R)+\kappa_R\Psi(g_R-f_R^2/R)=0.          \tag{D7}
\]
The Bessel equation gives \(j_1''(R)=-2\kappa_R/R\) and \(j_1'''(R)=(8/R^2-1)\kappa_R\). Thus the third-order identity from (D4) is exactly
\[
 U_3+f_RU_2'+g_RU_1'+\tfrac12f_R^2U_1''
 -2\kappa_R\Psi f_Rg_R/R+c_R\kappa_R\Psi f_R^3
 +\kappa_R\Psi h_R=0                                  \tag{D8}
\]
on \(r=R\). This checks every nonlinear cubic term.

For completeness, the real compatibility in (D6) is not a sixth equation left unsolved. For the finite genuine Helmholtz polynomial \(P=\sum_{j<n}t^jU_j\), its trace on the lower graph begins with \(t^nL_{R,n}\). Conservation of \(\operatorname{Im}(\bar P\nabla P)\) on the actual moving annulus, with each graph given its outward-from-the-ball normal, gives at that first nonzero order
\[
 b^2\kappa_b\operatorname{Im}\int\bar\Psi L_{b,n}
 =a^2\kappa_a\operatorname{Im}\int\bar\Psi L_{a,n}.
\]
Normal, area, and normal-derivative corrections start at the next order, since the trace already vanishes through \(n-1\). Therefore \(\operatorname{Im}\delta_+=0\). The same argument at degree three gives (D4); for degree two one can use the exact current of \(W_p\). The projection identities in the next lemma prove (D6) corrects precisely all three complex degree-one trace equations. Adding \(t^nU_n,t^n\rho_{R,n}\) then makes the full degree-\(n\) boundary Taylor coefficient zero. This establishes the formal sequence with no convergence assertion yet.

# Lemma 1: base cluster, exact gauge, and the five real controls

## statement

Set
\[
 s=\sqrt{3/(4\pi)},\quad Y_i=s\theta_i\ (i=x,y,z),\quad
 N=\int_a^b j_1(r)^2r^2\,dr>0,\quad \phi_i=j_1(r)Y_i/\sqrt N.
\]
The real Dirichlet eigenspace at eigenvalue one in \(\Omega_0\) is exactly the span of the three orthonormal functions \(\phi_i\). For any fixed \(R_*\in(a,b)\), define on fields smooth near that sphere
\[
 \mathcal L_i(W)=R_*^2\int_{S^2}
 [W(R_*\theta)y_1'(R_*)Y_i
       -y_1(R_*)Y_i\partial_rW(R_*\theta)]\,d\theta.    \tag{1.1}
\]
For a Helmholtz solution \(W\), this is exactly its total \(j_1Y_i\) coefficient, so \(\mathcal L_i(\phi_j)=N^{-1/2}\delta_{ij}\). The map \(v\mapsto P_1(\Psi v)\) from \(\mathcal Q\) is injective and has real rank five, with image precisely the degree-one complex fields whose \(\Psi\) coefficient is real.

## proof

Separation into all spherical harmonics reduces the base kernel to the determinants \(\Delta_l\). The spherical Wronskian is
\[
 j_l(r)y_l'(r)-j_l'(r)y_l(r)=1/r^2.                    \tag{1.2}
\]
It follows directly from the radial ODE (the left side times \(r^2\) is constant), with its constant equal to one from \(j_l\sim r^l/(2l+1)!!\), \(y_l\sim-(2l-1)!!r^{-l-1}\) at positive \(r\downarrow0\). In particular \(y_1(R)=-1/(R^2\kappa_R)\), verifying the sign and formula for \(\tau\).

The positive finite identity
\[
 r^2|h_l(r)|^2=Q_l(r)=\sum_{m=0}^l
 {(l+m)!\over(l-m)!}{\binom{2m}{m}\over4^m r^{2m}}
\]
follows by the spherical recurrence, or from the third-order ODE for a squared radial solution and the coefficient ratio
\(c_{m+1}/c_m=(2m+1)(l(l+1)-m(m+1))/(2m+2)\), starting with \(c_0=1\).
For \(l\ge2\), \(Q_l>Q_1\). The continuous phase of \(h_l\) has derivative \(1/Q_l\) by (1.2). Between consecutive \(j_1\) zeros, the \(l=1\) phase increases by exactly \(\pi\); it is strictly increasing and the real part has no intervening zero. Every \(l\ge2\) increment is strictly between zero and \(\pi\), so \(\Delta_l>0\). For \(l=0\), \(\Delta_0=\sin(b-a)/(ab)\ne0\), since
\(a=\pi+\arctan a\), \(b=2\pi+\arctan b\), and \(\pi<b-a<3\pi/2\).
At \(l=1\), the radial Dirichlet kernel is exactly the multiples of \(j_1\). This proves the kernel statement. The bounded smooth Dirichlet Laplacian has compact resolvent, so this three-dimensional cluster is isolated.

Orthogonal projection of \(W\) onto \(Y_i\) satisfies the degree-one radial ODE, hence is \(A_i j_1+B_i y_1\). Inserting this into (1.1) and using (1.2) gives \(A_i\), with no further normalization or sign. The pairing is complex linear on complex fields; its restriction to real fields is real linear. On genuine Helmholtz fields it is independent of the chosen homologous sphere by Green's identity, but this independence will never be applied to off-constraint frame functions.

Finally
\[
 P_1(\Psi)=\Psi,\quad P_1(\Psi\bar\Psi^2)=\tfrac45\bar\Psi,
 \quad P_1(\Psi^3)=0,
\]
\[
 P_1(\Psi z\bar\Psi)=\tfrac25z,\quad P_1(\Psi z\Psi)=0. \tag{1.3}
\]
The nonzero ratios are \(\int(1-z^2)^2/\int(1-z^2)=4/5\) and \(\int z^2(1-z^2)/\int z^2=2/5\); the zero terms have incompatible azimuthal orders. Every real \(v\in\mathcal Q\) can be written uniquely as \(a_0+\xi\bar\Psi^2+\bar\xi\Psi^2+\eta z\bar\Psi+\bar\eta z\Psi\), for \(a_0\in\mathbb R\), \(\xi,\eta\in\mathbb C\). Formula (1.3) proves injectivity and surjectivity onto the stated hyperplane. Necessity of the real \(\Psi\) coefficient also follows from \(\int\bar\Psi\Psi v\in\mathbb R\). This is the full real-five versus complex-three calculation. ∎

# Lemma 2: an analytic cluster frame with a fixed-sphere trace gauge

## statement

For \(\lambda=(t,\beta)\in\mathbb R\times\mathbb R^5\) near zero, let
\[
 d_a=t f_a+t^2g_a+t^3h_a+\sum_j\beta_jq_j,\qquad
 d_b=t f_b+t^2g_b+t^3h_b,
\]
and let \(\Omega_\lambda\) be the annulus between \(r=a+d_a\) and \(r=b+d_b\). There is a smooth radial pullback \(T_\lambda\), equal to the identity on a fixed middle annulus, and a real analytic orthonormal rank-three frame \(E_\lambda\) of the pulled-back Dirichlet spectral cluster near one. There is a real analytic symmetric three-by-three matrix \(\mathscr B(\lambda)\), with \(\mathscr B(0)=0\), such that
\[
 (A_\lambda-1)E_\lambda=E_\lambda\mathscr B(\lambda),    \tag{2.1}
\]
where \(A_\lambda\) is the unitarily pulled-back Dirichlet Laplacian. The real matrix
\[
 G_{ij}(\lambda)=\mathcal L_i(Q_\lambda^{-1}E_\lambda e_j)
                                                               \tag{2.2}
\]
is real analytic on the full parameter neighborhood, and \(G(0)=N^{-1/2}I\). The pairing in (2.2) is always taken on the same fixed sphere.

## proof

Choose \(a<a_1<R_*<b_1<b\), and smooth radial cutoffs \(\chi_a,\chi_b\) which equal one near their respective endpoints and vanish on a neighborhood of \([a_1,b_1]\), with disjoint supports. Define
\[
 T_\lambda(r,\theta)=[r+\chi_a(r)d_a(\theta)+\chi_b(r)d_b(\theta)]\theta.
                                                               \tag{2.3}
\]
The radial derivative stays positive for small parameters; the radius stays positive. This is a diffeomorphism onto the graph annulus, smooth up to the boundary, analytic in the six parameters in every spatial \(C^m\) norm. It is the identity with all derivatives on the fixed middle annulus. Put \(J_\lambda=\det DT_\lambda>0\), and
\[
 Q_\lambda u=J_\lambda^{1/2}(u\circ T_\lambda).
\]
This is unitary from the moving \(L^2\) space to \(L^2(\Omega_0)\).

The fixed form domain is \(V=H_0^1(\Omega_0)\). The exact pulled-back form is
\[
 a_\lambda(v,w)=\int_{\Omega_0}J_\lambda
 DT_\lambda^{-T}\nabla(J_\lambda^{-1/2}v)\cdot
 DT_\lambda^{-T}\nabla(J_\lambda^{-1/2}w).
                                                               \tag{2.4}
\]
Use the sesquilinear version for real parameters on a complex Hilbert space, and complexify the real coefficient power series to discuss holomorphy. The coefficients and their derivatives are analytic in parameters. Adding the \(L^2\) inner product yields a coercive form uniformly near zero. Lax--Milgram and the operator Neumann formula give an analytic compact inverse \(C_\lambda=(A_\lambda+1)^{-1}\) on the fixed \(L^2\) space. Compactness follows from the bounded \(H_0^1\) image and Rellich compact embedding.

Take a small fixed contour around (1/2), containing no other spectrum of \(C_0\) and not containing zero. The Neumann formula for the contour resolvent gives an analytic Riesz projection
\[
 P_\lambda={1\over2\pi i}\oint(z-C_\lambda)^{-1}\,dz.
\]
It has rank three by \(\|P_\lambda-P_0\|<1\). For real parameters it is real and orthogonal. Write \(\Phi e_i=\phi_i\), and set
\[
 M_\lambda=\Phi^*P_\lambda\Phi,\qquad
 E_\lambda=P_\lambda\Phi M_\lambda^{-1/2}.              \tag{2.5}
\]
The inverse square root has a convergent power series near \(I\), so this is a real analytic orthonormal frame, with \(E_0=\Phi\). No analytic diagonalization of individual eigenvectors in several parameters is used.

The frame is analytic in every Sobolev norm up to the fixed boundary. Here are the regularity details needed for the trace claim. On a fixed small complex parameter neighborhood, the complexified form remains invertible \(H_0^1\to H^{-1}\) and uniformly strongly elliptic. Smooth Dirichlet elliptic regularity gives the same inverse \(C_\lambda:H^s\to H^{s+2}\cap H_0^1\) for every integer \(s\ge0\). Its holomorphy in those spaces follows locally from the inverse identity on the fixed strong domain and that regularity, at every point of the same neighborhood. Each finite \(s\) has its own bound on compact parameter subsets. On the cluster, \(C_\lambda\) is invertible; inserting \(z^{-m}\) into the Riesz integral gives bounded analytic \(R_{m,\lambda}\) with \(P_\lambda=C_\lambda^mR_{m,\lambda}\). Hence \(P_\lambda:L^2\to H^{2m}\) is analytic. Sobolev embedding yields the required \(C^m\) assertions.

Set \(D_\lambda=E_\lambda^*C_\lambda E_\lambda\), and define
\[
 \mathscr B(\lambda)=D_\lambda^{-1}-2I.
\]
This is real symmetric and analytic and gives (2.1). The physical columns \(v_{j,\lambda}=Q_\lambda^{-1}E_\lambda e_j\) are smooth on the graph annulus. On the fixed middle annulus, \(T_\lambda=\mathrm{id}\) and \(J_\lambda=1\), so they equal \(E_\lambda e_j\) there. Fixed-sphere value and normal derivative traces are continuous on, for example, \(H^3\) in a collar, so (2.2) is real analytic. Lemma 1 gives its base value and therefore invertibility near zero.

Off the spectral zero constraint the physical columns can satisfy \((-\Delta-1)v_j=\sum_kv_k\mathscr B_{kj}\ne0\). No deformation invariance of their pairings has been assumed. A nonanalytic spatial cutoff causes no difficulty: only smooth spatial regularity and analytic parameter dependence were used in (2.3)--(2.5). ∎

# Lemma 3: the exact Hadamard derivative has five independent control directions

## statement

For radial boundary velocities \(v_a,v_b\), the derivative of the matrix in Lemma 2 at zero is
\[
 \dot{\mathscr B}_{ij}={a^2\kappa_a^2\over N}\int v_aY_iY_j
              -{b^2\kappa_b^2\over N}\int v_bY_iY_j.    \tag{3.1}
\]
With \(v_a=\sum\dot\beta_jq_j\), \(v_b=0\), the derivative of the entries ((11,22,12,13,23)) is invertible.

## proof

Let \(V=\dot T_0\) and let \(w_i\) be the Eulerian derivative of the physical frame column. Differentiation of (2.1) and of the actual boundary zero trace gives
\[
 (-\Delta-1)w_i=\sum_j\phi_j\dot{\mathscr B}_{ji},\qquad
 w_i|_{\partial\Omega_0}=-(V\cdot\nu)\partial_\nu\phi_i.
\]
Green's identity with \(\phi_k\) gives
\[
 \dot{\mathscr B}_{ki}=-\int_{\partial\Omega_0}
 (V\cdot\nu)\partial_\nu\phi_i\partial_\nu\phi_k.
\]
The inner shell normal is \(-\theta\), whereas the outer normal is \(\theta\). This proves (3.1), including its inner positive sign. The Jacobian derivative is accounted for by the unitary pullback: explicitly \(w_i=\dot E_0e_i-V\cdot\nabla\phi_i-\tfrac12(\operatorname{div}V)\phi_i\).

Since \(Y_i=s\theta_i\), put \(\gamma=a^2\kappa_a^2s^2/N>0\). The five-coordinate derivative is \(\gamma\) times
\[
 \begin{pmatrix}
 4\pi/3&8\pi/15&0&0&0\\
 4\pi/3&-8\pi/15&0&0&0\\
 0&0&8\pi/15&0&0\\
 0&0&0&8\pi/15&0\\
 0&0&0&0&8\pi/15
 \end{pmatrix}.                                      \tag{3.2}
\]
Its determinant is \(-2(4\pi/3)(8\pi/15)^4\gamma^5\ne0\). These are exact spherical moments: \(\int\theta_i^2=4\pi/3\), \(\int\theta_i^4=4\pi/5\), \(\int\theta_i^2\theta_j^2=4\pi/15\), and odd moments vanish. ∎

# Lemma 4: the gauge determines an analytic spectral branch

## statement

Let \(\mathcal A_n=(\mathcal L_i(U_n))_{i=x,y,z}\) and let \(\mathcal A(t)=\sum_{n=0}^3t^n\mathcal A_n\). There are unique small real analytic control functions \(\beta(t)\), with \(\beta(0)=0\), and a specific analytic field \(\mathcal U_t\) obtained below, such that it is zero on both graph boundaries, solves \((\Delta+1)\mathcal U_t=0\) there, and has \(\mathcal L(\mathcal U_t)=\mathcal A(t)\). Its real and imaginary parts are independent.

## proof

The exact gauge polynomial in fact has degree one. With the \(X_1\) from the full seed definition,
\[
 \mathcal A(t)=s^{-1}\left[(1-t)(1,i,0)^T
             +t\left(3i+{X_1\over h_1(a)}\right)(0,0,1)^T\right]. \tag{4.1}
\]
Indeed the plane's degree-one regular term is \(3ij_1z\); the only degree-one term in \(V_p\) is \(X_1h_1z/h_1(a)\); subtracting \(U_0\) gives the remaining term. For \(n=2,3\), and for every \(n\ge4\), (D2) sets the total regular degree-one coefficients to zero. In the tail-sum notation, \(X_1=6\overline{S_3}\), since \(j_1(a)=0\). In particular (4.1) does not prescribe the degree-one incident coefficients at orders two and higher.

For all small \(\lambda=(t,\beta)\), not just on a solution set, define
\[
 c(\lambda)=G(\lambda)^{-1}\mathcal A(t).
\]
This is a complex vector real analytic in real parameters. At zero it equals \(\sqrt N\,s^{-1}(1,i,0)^T\). Thus \(\operatorname{Re}c\) and \(\operatorname{Im}c\) remain linearly independent. Apply real Gram--Schmidt to these two vectors and take the oriented cross product for the third vector. This gives a real analytic \(O(\lambda)\in SO(3)\), \(O(0)=I\), whose first two columns span those vectors. Positivity of the two normalization denominators near their nonzero base values proves analyticity directly.

Let \(F(t,\beta)\in\mathbb R^5\) be the entries ((11,22,12,13,23)) of
\[
 O(t,\beta)^T\mathscr B(t,\beta)O(t,\beta).
\]
It is analytic and zero at zero. Since \(\mathscr B(0)=0\), every term involving a derivative of \(O\) vanishes in the linearization. Consequently \(D_\beta F(0,0)\) is precisely (3.2), and is invertible. The finite-dimensional real analytic implicit function theorem gives a unique analytic \(\beta(t)\) near zero with \(F(t,\beta(t))=0\).

For this branch the symmetric rotated matrix has the form \(\operatorname{diag}(0,0,\mu(t))\). The last entry may vanish. Thus the kernel has dimension at least two; no claim of exact multiplicity two is made, and the base multiplicity is three. In particular \(\mathscr B(t,\beta(t))c(t,\beta(t))=0\). Define
\[
 \mathcal U_t=Q_{t,\beta(t)}^{-1}E_{t,\beta(t)}c(t,\beta(t)). \tag{4.2}
\]
Equation (2.1) proves its exact Helmholtz equation and both exact zero boundary conditions. Its Cauchy gauge is \(Gc=\mathcal A(t)\) by construction. The real and imaginary parts are independent because the physical frame is an isometry and the coefficient vectors are independent. Pulling back (4.2) gives \(\mathcal U_t\circ T_{t,\beta(t)}=J_{t,\beta(t)}^{-1/2}E_{t,\beta(t)}c(t,\beta(t))\), analytic in every \(C^m\) norm. At zero it is exactly \(U_0\). ∎

# Lemma 5: all-order formal uniqueness, including orders one through three

## statement

The branch of Lemma 4 has \(\beta(t)=O(t^4)\). Its graph Taylor coefficients equal all the frozen canonical \(\rho_{R,n}\), and its Eulerian field Taylor coefficients equal all the canonical \(U_n\). In particular the outer graph is exactly the cubic graph in (D4).

## proof

All the needed derivatives exist on the fixed closure after pullback by Lemma 2. Define Eulerian coefficient functions \(\widetilde U_n\in C^\infty(\overline\Omega_0)\) recursively by formally undoing the finite Taylor composition with \(T_{t,\beta(t)}\). At every given order this uses only finitely many parameter and spatial derivatives; it never assumes convergence of a series composed with an arbitrary smooth function. On each compact subset of the open base annulus these are the ordinary physical derivatives, divided by (n!): the actual inverse diffeomorphism is smooth in parameters and space there. Consequently \((\Delta+1)\widetilde U_n=0\) on \(\Omega_0\), and the exact pulled-back zero trace gives their full boundary Taylor identities. On the fixed middle annulus \(T\) is the identity, so \(\mathcal L(\widetilde U_n)=[t^n]\mathcal A(t)\).

At \(n=0\) the field and graphs agree. Suppose they agree below some \(n\ge1\). The outer graph coefficient at order \(n\) is the same in both constructions: it is the prescribed \(f_b,g_b,h_b\) for \(n=1,2,3\), and zero thereafter. Let \(v_n\) be the actual inner graph coefficient minus the canonical one. For \(n=1,2,3\), \(v_n=\sum_j[t^n]\beta_jq_j\); for \(n\ge4\), it is this same sum minus \(\rho_{a,n}\). Thus always \(v_n\in\mathcal Q\).

Subtract the two order-\(n\) boundary identities. Every lower-order term cancels. The new order-\(n\) graph coefficient appears only multiplied by \(\partial_rU_0(R)=\kappa_R\Psi\). Therefore the difference field \(D_n=\widetilde U_n-U_n\) satisfies
\[
 (\Delta+1)D_n=0\ \hbox{in }\Omega_0,\qquad
 D_n(a\theta)=-\kappa_a\Psi v_n,\quad D_n(b\theta)=0.   \tag{5.1}
\]
Apply Green's identity to \(D_n\) and each \(j_1(r)Y_i\), which vanishes on both boundary spheres. Its inner normal derivative is \(-\kappa_aY_i\). Since \(a^2\kappa_a^2\ne0\), (5.1) gives
\[
 \int_{S^2}\Psi v_nY_i=0\quad(i=x,y,z),\qquad
             P_1(\Psi v_n)=0.
\]
The real-five injectivity in Lemma 1 forces \(v_n=0\). Thus \(D_n\) has zero trace at both boundaries and belongs to the complexification of the base kernel, by Lemma 1. It has zero regular degree-one gauge: for \(n\le3\) both gauges are the prescribed seed coefficients, and for \(n\ge4\) both are zero. The pairing on a pure base kernel element \(\sum d_i j_1Y_i\) equals its coefficient vector \(d\). Therefore \(D_n=0\).

This is an induction starting at \(n=1\), not only at \(n=4\). At its first step it forces \([t]\beta=0\) and matches \(U_1=W_p-U_0\). At its second it forces \([t^2]\beta=0\) and matches the actual \(g_R=e_R^{(2)}+f_R+f_R^2/R\) and \(U_2\). At its third it forces \([t^3]\beta=0\), matching the whole \(h_R=\eta_R+2f_Rg_R/R-c_Rf_R^3\) and \(U_3\). All further steps match (D5)--(D6). No re-selection of any seed coefficient occurs. ∎

# Countertests, standard dependencies, and reproduction boundary

The off-constraint surface-invariance assertion has a concrete counterexample. Take \(w=j_1(\lambda r)Y_i\), \(v=y_1(r)Y_i\), with \(\lambda\ne1\). Their radial flux obeys
\[
 {d\over dr}\{r^2(wv'-vw')\}=(\lambda^2-1)r^2wv,
\]
which is not identically zero. Therefore one must not move the gauge surface while treating arbitrary spectral columns as wavenumber-one Helmholtz fields. The fixed middle-annulus construction in Lemma 2 is the repair.

If the gauge were removed, adding any base \(j_1Y_i\) would preserve the zero-boundary difference at its first free order; full field formal uniqueness would be false. If the allowed graph space were enlarged to include \(5\theta_z^2-1\), its image under \(v\mapsto P_1(\Psi v)\) is zero, since \(P_1(\Psi z^2)=\Psi/5\). Thus the exact five-dimensional control boundary is essential. Also \(\operatorname{diag}(0,0,0)\) is admitted by the five spectral equations; they cannot imply exact multiplicity two. These tests constrain the claims rather than being evidence from a numerical truncation.

The standard functional-analytic tools used above have the following exact scopes. Lax--Milgram: a bounded coercive sesquilinear form on a Hilbert space gives a unique bounded inverse from its antidual. Applied here to \(H_0^1(\Omega_0)\) after a positive mass shift, and to sufficiently small complex coefficient perturbations. Rellich: \(H_0^1(\Omega_0)\) embeds compactly into \(L^2(\Omega_0)\) for this bounded smooth domain. Smooth Dirichlet elliptic regularity: a uniformly strongly elliptic second-order operator with smooth coefficients, homogeneous Dirichlet condition on this smooth fixed boundary, and \(H^s\) forcing has its weak solution in \(H^{s+2}\), with locally uniform estimates for the smooth coefficient family. The compact self-adjoint spectral theorem and the resolvent identity give the isolated finite-rank Riesz projection; the particular parameter frame was constructed above. The finite-dimensional analytic IFT states that an analytic \(F:\mathbb R\times\mathbb R^5\to\mathbb R^5\) with \(F(0,0)=0\) and invertible \(D_\beta F(0,0)\) has one unique small analytic zero branch. All these assumptions were checked at their use. None is an imported specialized paper claim or a hidden global extension theorem.

Native theorem search was run for the analytic multiple-eigenvalue reduction and for the rank-five/formal-uniqueness claim, followed by early web background search. The returned splitting theorem in arXiv:1505.02453 assumes a simple slope; the returned Neumann and Steklov statements have different boundary problems. Web results concerning multiplicity-constant eigenspaces do not cover a triple-to-double kernel. None was adopted as a proof premise, so no unread paper theorem is imported. The argument instead supplies its cluster, Hadamard, and gauge derivations directly. Native memory records preserve the queries, applicability failures, countertests, and proof steps.

To reproduce the finite seed check, execute only the installed authorized interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/relay001/continuation_010/analytic_gauge_seed_replay.py' --output 'logs/relay001/continuation_010/analytic_gauge_seed_replay.json'
```

Use a new output name for any later replay to preserve the current JSON. The rest of the proof is the exact operator and finite-moment calculation above. No finite numerical computation proves analyticity, the all-order induction, or the original inverse theorem. Source code and raw finite logs are retained; no package was installed, no external workspace read, and no native verifier, Git, control, or Goal operation was performed by this worker.

# Theorem: the entire canonical formal jet has an actual analytic annular realization

## statement

For the exact normalized canonical data (D1)--(D6), there is \(\varepsilon_0>0\), a real analytic function \(\beta:(-\varepsilon_0,\varepsilon_0)\to\mathbb R^5\) with \(\beta(t)=O(t^4)\), and a complex field \(\mathcal U_t\) on the bounded annulus between
\[
 r_a(t,\theta)=a+t f_a+t^2g_a+t^3h_a+\sum_{j=1}^5\beta_j(t)q_j,
 \qquad
 r_b(t,\theta)=b+t f_b+t^2g_b+t^3h_b,
\]
such that the graphs are positive, strictly nested, real analytic embedded spheres, \((\Delta+1)\mathcal U_t=0\) on the annulus, and \(\mathcal U_t=0\) on both whole graph boundaries. The real and imaginary parts are independent Dirichlet eigenfunctions at the exact eigenvalue one. The kernel dimension is at least two, and is three at \(t=0\).

Under the explicit identity-middle-annulus pullback (2.3), the field is real analytic in \(t\) in every fixed \(C^m\) norm on the closed reference annulus. Every Eulerian Taylor coefficient is exactly \(U_n\), and every graph Taylor coefficient is exactly \(\rho_{R,n}\). In particular the complete canonical graph series converges for one positive parameter radius. On the fixed closed middle annulus \(a_1\le r\le b_1\), the series \(\sum_{n\ge0}t^nU_n\) converges to the actual field in every fixed \(C^m\) norm, with a positive radius obtainable from the analytic parameter neighborhood. This is convergence of the actual prescribed all-order jet on a bounded annulus, not merely finite-order realization or a smooth Borel interpolation.

## proof

Lemmas 1--4 construct the analytic branch and exact field with their full regularity and rank constraints. Lemma 5 proves equality of every canonical coefficient, including the first three, and \(\beta=O(t^4)\). Analyticity of \(\beta\) proves convergence of its vector series. Since the graph is the fixed cubic plus this finite linear combination of the \(q_j\), this is convergence of the complete graph series in every sphere \(C^m\) norm. On the fixed middle annulus the pullback and Jacobian are identities; the analytic pulled-back field is therefore the physical field itself there, and its Taylor coefficients are \(U_n\). Its analytic power series converges there as asserted. Positivity and strict nesting follow from compactness of the sphere, the positive base radii, and the fixed gap \(b-a\). Each graph bounds a smooth radial ball with connected exterior. These geometric facts do not change the field's proved annular domain. ∎

## scope limitations and first open arrow

This theorem does not assert a single global entire incident field, outgoing continuation of this field outside the outer graph, full far-field equality, or a coefficient-one plane wave. Every fixed Taylor coefficient separately has an entire-plus-outgoing representative, but the common analytic radius just proved is for a bounded annulus. No estimate here exchanges that parameter radius with arbitrarily large spatial radii or imposes the exact plane's entire incoming coefficient sequence. The first open arrow for this packet is: **the resulting analytic annular field has the required global entire-plus-outgoing Cauchy realization**. The root's separate original-target attack must in addition address the fixed coefficient-one plane. This local theorem alone resolves neither original alternative A nor original alternative B.

Terminal lane verdict: CHECKPOINT.

```


# Complete accompanying file: CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md

```text
# The actual annular Cauchy range: automatic outgoing convergence and an all-or-null parameter test

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Private bounded research manuscript; no native verification or publication.

Dependency tags: UNCONDITIONAL_FROM_EXPLICIT_LOCAL_ANALYTIC_FAMILY_HYPOTHESES
for Sections 1–6; CONDITIONAL_ON_THE_CANONICAL_ALL_JET_GAUGE for Section 7.
The exploratory gauge in c009/NEXT_RESEARCH_INPUT.md is not assumed proved
by a verdict or by the existence of its draft. No original fixed-plane
uniqueness or counterexample conclusion is claimed.

## 1. Precise input and what is new in this test

Use frequency one. Write j_l,y_l for the spherical Bessel functions,
h_l=j_l+i y_l, D_l=(2l-1)!! and E_l=(2l+1)!!, with D_0=E_0=1.
Choose a real orthonormal spherical-harmonic basis Y_lm, -l<=m<=l.
Its complex span is used for complex fields. All pairings below are
complex bilinear, with no conjugation of the field or test wave.

Let Delta={t in C:|t|<delta} be a fixed parameter disk. For real t near
zero let U_t be a Helmholtz field on a moving annulus whose boundaries
enclose the origin and stay near two distinct positive-radius spheres.
Assume a fixed reference annulus A and radial diffeomorphisms

    T_t(r,theta)=rho_t(r,theta)theta

identify these annuli for real t. On every compact reference subannulus,
rho_t and w_t=U_t composed with T_t extend holomorphically in t with
values in every fixed C^m norm. The radial Jacobian and rho_t are
nonzero on a sufficiently small complex parameter disk. These are
precisely the sort of pullback conclusions supplied by an analytic
Riesz-frame construction; joint holomorphic evaluation of U_t at an
arbitrary complex physical point is NOT a hypothesis.

Choose a reference middle sphere r=c. Shrink delta once, if needed, so
its image Sigma_t is a positive radial sphere for real t and, for all
t in Delta, rho_t(c,theta) lies in a compact complex annulus

    0<m<=|rho_t(c,theta)|<=M<r_+.

Here r_+ is a fixed real radius still inside the common upper portion
of the actual annuli for small real t. The coefficients of T_t, their
needed derivatives, and the pulled Cauchy data are bounded on compact
parameter subdisks. It is enough to have the displayed bounds on such
subdisks; a slightly smaller initial disk gives global bounds when
desired. There is also a fixed real spherical annulus around c contained
in all small real moving annuli.

The first conclusion is stronger than saying that every finite outgoing
jet converges separately. The outgoing field determined by these exact
Cauchy data, its far field, and its regular j_l completion all have a
common nonzero parameter disk. The only unresolved global extension
belongs to the other, irregular-test coefficient functional.

The second conclusion is a parameter dichotomy. For this particular
analytic local family, either the incident is jointly globally entire
throughout the connected complex parameter disk, or the real parameters
at which a globally entire incident exists form a set of Lebesgue
measure zero. This is not an assertion that the second alternative
actually occurs for the proposed canonical family.

## 2. Exact bilinear Cauchy functionals and their signs

For a solution phi smooth near a real closed surface Sigma define

    B_Sigma(U,phi)=int_Sigma [U partial_nu phi-phi partial_nu U] dS,  (2.1)

where nu points outward from the region containing the origin. If U
and phi solve Helmholtz between two homologous such surfaces, Green's
identity makes (2.1) the same on both. This is the outward-from-ball
orientation; on the inner boundary of the annulus it is the negative
of the annulus's outward normal.

For real t, on a fixed spherical subannulus write

    U_t(r,theta)=sum_lm [alpha_lm(t)j_l(r)+beta_lm(t)y_l(r)]Y_lm(theta). (2.2)

Angular projection gives the radial ODE and the usual unique two-wave
decomposition. Orthogonality and j_l y_l'-j_l' y_l=r^(-2) give exactly

    alpha_lm = B(U,y_lY_lm),
    beta_lm  =-B(U,j_lY_lm),
    d_lm     = i B(U,j_lY_lm)=-i beta_lm,
    z_lm     =-i B(U,h_lY_lm)=alpha_lm+i beta_lm=alpha_lm-d_lm.       (2.3)

Thus

    U=sum z_lm j_lY_lm + sum d_lm h_lY_lm.                         (2.4)

Each functional in (2.3) can be evaluated on the actual moving middle
surface Sigma_t. Its analytic extension uses only pullback data. In
radial coordinates the vector surface element is

    nu dS=[rho^2 theta-rho grad_S rho]dtheta.                       (2.5)

Also grad_x U(T_t x)=DT_t(x)^(-T) grad_x w_t(x). The test function
phi(rho theta) and its physical gradient are evaluated by their
explicit radial and spherical formulas. Equations (2.1),(2.5) therefore
define a holomorphic function of t on Delta. Inverses of the radial
Jacobian and square-free expression (2.5) are analytic there. This
does not compose a merely smooth field with a complex physical point.

For a real outer zero boundary Gamma_b(t), (2.3) simplifies to

    z_lm(t)= i int_Gamma_b(t) h_l(r)Y_lm(theta) partial_nu U_t dS,
    d_lm(t)=-i int_Gamma_b(t) j_l(r)Y_lm(theta) partial_nu U_t dS.     (2.6)

These are exact adjoint Cauchy tests of the particular normal density
q_t=partial_nu U_t. They are not arbitrary test loads selected to
demonstrate bad range. No finite resonance or zero of y_l appears in
these formulas: they use the Wronskian, not division by y_l(c).

## 3. The outgoing field, far field and regular completion are automatic

We give the full estimates. The entire regular series is

    j_l(r)=r^l/E_l sum_s>=0 (-r^2/4)^s/[s!(l+3/2)_s].              (3.1)

For |r|<=M and any fixed number of radial derivatives it bounds j_l
by C(1+l)^p M^l/E_l, after changing a fixed constant for derivatives
and using the positive lower bound m when convenient. The derivative
recurrence only shifts the index a fixed number of times. Real sphere
harmonics and any fixed derivatives have polynomial bounds in l,
uniformly in m. For example the addition formula gives the zeroth
bound and rotation words give all derivatives; their operator norms
in degree l are at most sqrt(l(l+1)).

Apply these estimates directly to (2.1),(2.5). On every compact
parameter K subset Delta there are C_K,p and a finite M_K such that

    |d_lm(t)| <= C_K(1+l)^p M_K^l/E_l, t in K.                    (3.2)

This controls all m, including the polynomial multiplicity 2l+1.
Consequently d_lm is rapidly decreasing, indeed factorially small,
uniformly on K. The degree-zero terms are harmless separate finite
terms. The same bound holds for any fixed t-derivative on a smaller
parameter compact by Cauchy's formula.

For completeness the exact finite Hankel formula and its reversal are

    h_l(r)=(-i)^(l+1)e^(ir)/r
       sum_q=0^l i^q(l+q)!/[q!(l-q)!(2r)^q],
    i r^(l+1)h_l(r)/D_l
       =e^(ir)sum_s=0^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_q=0^(s-1) 2(l-q)/(2l-q), 0<p_(l,s)<=1.         (3.3)

The first follows inductively from h_0,h_1 and the three-term
recurrence. Thus on every compact positive radial interval,
|h_l(r)|<=C D_l r^(-l-1), with fixed radial/angular derivatives costing
polynomial factors. Equations (3.2),(3.3) and D_l/E_l=1/(2l+1)
show that

    s_t(r,theta)=sum_lm d_lm(t)h_l(r)Y_lm(theta)                   (3.4)

converges holomorphically in t, with all physical derivatives, on
K times each real compact set r>M_K. There is no extra parameter loss
for a fixed r beyond a bound M valid on the chosen whole disk.

Radiation and the far-field limit require a separate uniform argument,
not only compact-r convergence. Fix r_0>M_K. The finite polynomial in
(3.3), estimated at r_0 in the unreversed powers 1/r, gives for r>=r_0

    |h_l(r)|<= e^(r_0)D_l r_0^(-l)/r,
    r |(partial_r-i)h_l(r)|
                <=(l+1)e^(r_0)D_l r_0^(-l)/r.                   (3.5)

Indeed the absolute sum at r_0 is at most e^(r_0)D_l r_0^(-l);
differentiating each e^(ir)r^(-q-1) introduces q+1<=l+1.
Combined with (3.2), (3.5) is summable over all l,m and all fixed
angular derivatives. It proves uniform Sommerfeld radiation and the
normally convergent far field

    s_t^infinity(theta)=sum_lm (-i)^(l+1)d_lm(t)Y_lm(theta).       (3.6)

The far-field map is holomorphic on the original parameter disk with
values in every C^m(S2); it does not inherit an unknown global-entire
radius from the incidence.

There is a useful further separation. The regular completion

    J_t(x)=sum_lm d_lm(t) j_l(r)Y_lm(theta)                       (3.7)

is jointly holomorphic on Delta times all C3. To see the origin and
complex null cone, let H_lm(x)=r^lY_lm(theta) be the homogeneous
harmonic polynomial and use

    j_l(r)Y_lm(theta)=H_lm(x)
       sum_s>=0 (-1)^s(x dot x)^s/[2^s s!(2l+2s+1)!!].            (3.8)

On |x|<=L the solid-harmonic addition identity, or its finite polynomial
coefficients, bounds |H_lm(x)| by C(1+l)^p(C_0 L)^l. The remaining
sum is bounded by E_l^(-1)exp(C_L/(2(2l+3))). Thus (3.2) leaves an
E_l^(-2) majorant, summable normally on every complex compact.
All fixed derivatives follow by Cauchy estimates.

In fact J_t is a smooth-density Herglotz field for real t, and its
density depends holomorphically in every C^m norm. With the real
harmonic basis the exact plane-wave identity is

    int_S2 e^(ix dot omega)Y_lm(omega)domega
                     =4pi i^l j_l(r)Y_lm(theta).

The density sum d_lm(t)Y_lm(omega)/(4pi i^l) converges in every C^m by
(3.2). This automatic entire/Herglotz correction cannot remove a
failure of global entire extension of the other standing component.

## 4. Exact entire range for the remaining irregular-test coefficients

Put

    a_lm(t)=alpha_lm(t)/E_l,
    A_l(t)=(sum_m |a_lm(t)|^2)^(1/2).                            (4.1)

On a compact parameter set, the y_l test in (2.3), the finite Hankel
bound at complex radius with |rho|>=m_K, and (3.1) imply

    A_l(t)<=C_K(1+l)^p B_K^l.                                  (4.2)

For example |h_l(rho)|<=exp(2M_K)D_l m_K^(-l-1) follows from
(3.3); fixed derivatives only alter polynomial factors and constants.
Since D_l/E_l=1/(2l+1), this proves (4.2) for some finite B_K.
It is a local exponential bound uniform in parameter, not the
supergeometric bound needed globally.

For a fixed real t the following are equivalent:

1. The exact local annular U_t is the restriction of v_t+s_t, where
   v_t solves Helmholtz smoothly on all R3 and s_t is outgoing in an
   exterior overlapping the upper part of the annulus.
2. A_l(t) is supergeometric: for every T>0,
   sup_l T^l A_l(t)<infinity.
3. z_lm(t)/E_l is supergeometric, uniformly in its degree's m indices.

Necessity: an entire real-space Helmholtz field has only regular modes.
Its degree-l sphere norm at any real radius R bounds its coefficient
vector multiplied by j_l(R). Formula (3.1) gives
j_l(R)>=R^l/(2E_l) for all sufficiently large l. Since R is arbitrary,
the normalized incident coefficients are supergeometric. The outgoing
coefficients are uniquely d_lm by the two-wave decomposition. Relation
z=alpha-d and (3.2) show that 2 and 3 are equivalent.

Sufficiency: (3.8) and the supergeometric bound construct the regular
standing field A_t(x)=sum alpha_lm j_lY_lm holomorphically on all C3.
Set v_t=A_t-J_t. Then its coefficients are z=alpha-d. The outgoing
series (3.4) exists on r>M_K. For a sufficiently small initial parameter
disk, M_K<r_+ as in Section 1, so it overlaps the actual annulus. Angular
ODE uniqueness there identifies v_t+s_t with U_t. Unique continuation
identifies them throughout the connected annulus. One may glue
s_t=U_t-v_t across it to the exterior of the inner boundary; the pieces
agree on a genuine open overlap. This proves a common physical incident
and outgoing representation for the two zero boundaries if that is the
setting of U_t. The common incident is the uniquely determined v_t,
not the prescribed coefficient-one plane unless its coefficients also
equal the plane coefficients exactly.

It is not correct to say that subtracting the now-known outgoing s_t
automatically defines v_t on the whole exterior. Before condition 2 is
proved, U_t is known only locally, so the subtraction gives only a local
germ. Its regular series may have a finite radius or continuation
singularities. The outgoing extension is automatic; the total local
field has not thereby been extended outside its known domain.

For complex parameters define the good set by condition 2, independently
of physical moving-domain language. A jointly entire regular incident
family on a parameter domain means holomorphic dependence on that
domain with normal convergence on every compact subset of C3.

## 5. A complete parameter dichotomy, requiring no generic-data claim

We prove the following elementary analytic-family lemma.

Let f_l:D->C^(N_l) be holomorphic on a connected complex disk D,
where N_l is any finite dimension, and suppose

    sup_(t in K)||f_l(t)|| <= C_K B_K^l(1+l)^p_K                 (5.1)

for every compact K subset D. Let E be a positive-Lebesgue-measure
subset of a real interval inside D such that ||f_l(t)|| is
supergeometric for every t in E. Then on every compact K subset D,

    sup_l sup_(t in K) T^l||f_l(t)|| <infinity for every T>0.     (5.2)

Proof. We may take a bounded positive-measure subset of E lying in
the diameter of a closed upper half disk whose closure is contained
in D. Supergeometric decay is equivalent to
||f_l(t)||^(1/l)->0 for l>=1. There is a positive-measure compact
subset F of that diameter on which this convergence is uniform.
For an explicit measure argument, at level j choose an index n_j
so the exceptional set where some l>=n_j has root norm >e^(-j)
has measure at most |E|/2^(j+2). Remove their union and choose a
positive-measure compact subset of the remainder. Such n_j exist
by monotone convergence of these exceptional sets to the empty set.

The functions u_l=l^(-1)log||f_l|| are subharmonic, with -infinity
allowed at common zeros. From (5.1) they have a common finite upper
bound C on the closed half disk after increasing C for finitely many
l. On F, for any M>0, u_l<=-M for all sufficiently large l.
The subharmonic Poisson inequality in the half disk therefore gives

    u_l(t)<=C-(C+M)omega_F(t),                                  (5.3)

where omega_F is the harmonic measure of F on its diameter. This
inequality follows by integrating the actual boundary values, which
are bounded above by the indicated measurable piecewise bound; one
may first use (2l)^(-1)log(||f_l||^2+eta) and then let eta decrease
to zero.
The Poisson kernel is positive, so omega_F has a positive minimum
on every interior compact set. Since M is arbitrary, (5.3) proves
uniform supergeometric decay on a small closed disk in the upper
half disk.

Propagate it to all D without a genericity assumption. On a disk
centered at a point where such a smaller disk is already controlled,
the maximum of log||f_l|| on circles is convex in log radius. This
is the annular harmonic-majorant proof of the three-circle bound;
it applies to the subharmonic vector log norm. If the maximum on
the inner circle is <=-Ml and the larger circle maximum is <=Cl,
then on any strictly intermediate circle it is at most
[-lambda M+(1-lambda)C]l with lambda>0. Letting M be arbitrarily
large gives supergeometric decay on that larger interior disk.
A finite chain of overlapping disks reaches each compact subset
of the connected D. This proves (5.2). No infinite-dimensional
inverse function theorem, nonpolar-set theorem, or exchange of
pointwise limits with an unbounded alternating sum was used.

Apply the lemma to f_l=(alpha_lm/E_l)_m using (4.2). It yields:

    Either A_t and v_t are jointly entire on Delta x C3,
    or the good real-parameter set has Lebesgue measure zero.    (5.4)

The good set is measurable: the root-norm convergence condition is
a countable intersection/union of inequalities for continuous
functions of t. If positive measure occurs, (5.2),(3.8) give normal
convergence of the entire fields on every parameter/spatial compact.
Conversely a jointly entire family certainly makes every real
parameter good. The same result holds on any connected parameter
domain by the disk-chain proof.

Thus a SINGLE complex parameter in the analytic disk with failing
irregular-test range would prove that the good real set has measure
zero. This does not exclude isolated or other measure-zero real good
parameters, and no such bad parameter has been found here for the
specific canonical candidate. The result is a concrete alternative
test to attempts to bound every real parameter separately.

## 6. Exact mixed-jet criterion and why the outgoing jets already converge

Expand alpha_lm(t)=sum_n>=0 alpha_(n,lm)t^n and similarly d_lm.
For the standing regular jets define the actual weighted norms

    C_n(T)=sup_l T^l (sum_m |alpha_(n,lm)/E_l|^2)^(1/2),
    R(T)=[limsup_n C_n(T)^(1/n)]^(-1).                            (6.1)

For the mixed-jet radius assertions in this section, explicitly assume
C_n(T)<infinity for EVERY n>=0 and EVERY T>0. The canonical finite-order
construction supplies this assumption, but a general analytic local
annular family need not. Under this gate use the usual zero/infinity
conventions for the limsup. Low n do not affect the asymptotic root
radius, but their FINITENESS cannot be omitted: a constant local field
with a distant point-source singularity has C_0(T)=infinity for some T
and all positive-order jets zero. Section 5 does not require this gate.
The canonical construction supplies no bound uniform in n.

For any fixed r>0 the following are equivalent:

* R(T)>=r for every T>0;
* sum_n t^n sum_lm alpha_(n,lm)j_lY_lm converges holomorphically
  on |t|<r times all C3, in the weighted coefficient seminorms.

The forward implication is the Banach-valued power-series root
test in each seminorm: for |t|<=r'<r, the series of C_n(T)r'^n is
summable. Formula (3.8) then gives joint entire convergence. The
reverse implication can be proved directly from sphere projections:
on a compact parameter circle |t|=r'<r, the entire field's norms on
every real sphere are bounded. The positive large-l j_l lower bound
gives every coefficient seminorm uniformly there. Cauchy's parameter
formula yields C_n(T)<=C_(T,r')r'^(-n); let r' increase to r.

For the particular local analytic family these convergent jets must
be its actual alpha_lm(t), by scalar analytic uniqueness. Therefore
(6.1) is an exact test of its own Cauchy range, not of an arbitrary
replacement forcing. A common positive global radius exists exactly
when inf_T R(T)>0. If the local family is known on Delta and any
R(T)<delta, then it cannot be good on a positive-measure real set
inside Delta, by (5.4) and Cauchy's formula on compact subdisks.

Under the stated all-finite-jets gate there is consequently no
intermediate positive common global radius
strictly below delta: if inf_T R(T)>0, the small real interval furnished
by the power-series test has positive measure, so (5.4) upgrades the
joint entire family to all Delta and forces R(T)>=delta for every T.
Equivalently, for this analytically fixed local family,
inf_T R(T) is either zero or at least delta. This is a property of the
actual local analytic continuation, not of arbitrary formal jets.

The outgoing jets have no analogous unresolved parameter radius.
For any parameter circle |t|=r'<delta, (3.2) and Cauchy's formula give

    |d_(n,lm)|<=C_(r')(r')^(-n)(1+l)^p M_(r')^l/E_l.              (6.2)

For each r_0>M_(r'), this proves convergence of sum_n t^n s_n on
|t|<r', all compact real exterior sets r>r_0, and the full far field
in every C^m. Since r' can approach delta, the far-field family is
analytic on the whole local parameter disk. The corresponding
sum_n t^n J_n is jointly entire on Delta x C3 by its extra E_l factor.

In particular alpha_n and z_n=alpha_n-d_n have exactly the same
common-entire-radius issue: the d_n regular correction already has
radius at least delta in every global spatial seminorm. A possible
loss beyond delta is irrelevant to the stated local problem. One
must not describe both incident and outgoing convergence as open
once the analytic local family and its actual Cauchy data are known.

## 7. Direct specialization to the proposed canonical all-jet gauge

The conditional application here has explicit input hypotheses:
(i) the gauge supplies the analytic local family of Section 1;
(ii) its actual Eulerian jets are the specified canonical U_n;
(iii) every regular standing jet has geometric coefficients
|alpha_(n,lm)|<=C_n A_n^l (or, more generally, each C_n(T) is finite).
Constants in (iii) may depend on n. This packet does not establish
the proposed gauge or take a pending verification as proof of it.
The all-jet family and the individual entire-jet property are explicit
assumptions of this application, not extra conclusions of Sections1–6.
The canonical recursion formulas themselves were read in the complete
FINITE_ORDER_REALIZATION.md, not inferred from a previous verdict.
For n>=4 it sets the outer new displacement to zero, selects the
inner new displacement in the fixed five-dimensional real quadratic
span, and sets alpha_(n,1m)=0. The first three total fields are the
fixed U1=Wp-U0, U2=Z and U3=T. In particular v3 alone is not U3.

For real parameter, Green homology also permits extraction on a fixed
intermediate sphere. Differentiating that continuous Cauchy functional
uses the actual Eulerian jets U_n. Hence the Taylor coefficients of
the holomorphic moving-surface functionals in Section 2 are exactly
the canonical coefficients below. Only smooth real-parameter
differentiation is needed for this identification; analytic composition
of a general merely smooth physical field is still not assumed.

Let L_(R,n) be the exact finite coefficient-extraction load in that
source's (5.2), let rho_(R,n) be its exact (5.5), and put

    F_(R,n)=-L_(R,n)-kappa_R Psi rho_(R,n).

For l!=1, with Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a), the ACTUAL
coefficient inputs to (6.1) and (6.2) are

    alpha_(n,lm)=[F_(a,n,lm)y_l(b)-F_(b,n,lm)y_l(a)]/Delta_l,
    d_(n,lm)=-i[j_l(a)F_(b,n,lm)-j_l(b)F_(a,n,lm)]/Delta_l,
    z_(n,lm)=i[h_l(a)F_(b,n,lm)-h_l(b)F_(a,n,lm)]/Delta_l.        (7.1)

At l=1 they are alpha=0, d=-i F_a/y_1(a), z=i F_a/y_1(a).
The entire degree-one compatibility gives the other trace. The
finite l=0 mode uses its actual nonzero Delta_0. Formula (7.1) is
not a high-degree asymptotic and does not discard cancellation.
For n=2,3 use the frozen prescribed loads and their same radial
decomposition rather than reselecting their shapes.

For the intended canonical data, the complete finite recursion is the
source of hypothesis (iii). In this conditional application it is
assumed explicitly; geometric alpha coefficients imply C_n(T)<infinity
because E_l grows faster than every geometric sequence.
An analytic all-jet gauge would now ADD the uniform estimate (6.2)
for the same d_(n,lm), even though the finite-N theorem had not
controlled its constants over n. It would not automatically provide
the C_n(T) bounds for alpha.

Here is the sharply specified executable next input. Derive from the
actual loads (7.1), or from exact adjoint pairings (2.6), either:

* for some r>0 and every T, C_n(T)<=C_(T,r')r'^(-n) for all n
  and every r'<r; this proves actual entire incidence on |t|<r;
* a single T with limsup_n C_n(T)^(1/n)>delta^(-1); this disproves
  an entire family on the whole known local disk and triggers (5.4);
* a specific complex t in that disk and degrees l_j with
  limsup_j A_(l_j)(t)^(1/l_j)>0, using complete Taylor/Cauchy
  remainders; this also triggers (5.4).

None has been established here for the specific canonical alpha.
A large finite coefficient, an arbitrary bad Cauchy load, or the
known non-Herglotz quadratic coefficient proves none of these three
tests. The quadratic coefficient is still globally entire, hence
cannot by itself give a positive root limsup in degree. Likewise,
a complex-radius zero in an open-product trial map does not show a
singularity of this correlated exact solution's adjoint functional.

The positive result established here is the complete outgoing and
far-field convergence statement, the exact range extraction of the
actual density, and the proved all-or-null parameter reduction.
These close a genuine part of the global bridge while isolating one
specific remaining coefficient-growth test. They do not turn a
local annular field into an original fixed-plane obstacle pair.

```


# Fresh complete verification boundary

Independently verify the FULL exact highest-channel statement, all six sections of its complete proof, and the complete outgoing translated-dipole countertest. The appended full native analytic_gauge.md supplies exact seed/recursion definitions D1-D8 and the full nonresonance derivation, not a verdict as premise. The highest theorem's convergence assertions explicitly assume the analytic local family with those canonical jets; you need not reprove the appended analytic gauge theorem or rerun the unchanged expensive seed certificate merely for process completion. Check the actual seed Fourier support from the exact formulas, all indirect convolution paths, cubic interpolation, fourth-order full load, entire l>=m projection, the whole scaled Laurent series and its derivative convergence, material versus Eulerian and complex-radius domains, standing alpha versus incident alpha-d, and every normalized radius inference. The appended Cauchy proof supplies the complete analytic outgoing and mixed-jet statements if used, with all finite initial jet gates. In particular independently check whether the total-diagonal singularity implication accounts for the entire regular completion sum d*j as well as sum d*h; do not assume an outgoing singularity belongs to incidence. Verify the exact translated complex-null dipole's coefficients and true finite branch singularity, uniform outgoing domain, and identically zero incident part. No actual canonical lower bound or actual bad parameter is claimed. No unrestricted fixed-plane uniqueness or physical counterexample is claimed. Return complete native result with every error/gap. All model-backed roles gpt-6-astra / ultra.


Use AGENTS.md to verify the above proof for the statement.