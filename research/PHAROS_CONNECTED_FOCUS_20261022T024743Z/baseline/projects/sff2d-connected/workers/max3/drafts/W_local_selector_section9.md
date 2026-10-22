## 9. Actual-source selection by a localized fixed-collar comparison

This supplies a direct-layer alternative to conjugating the MT boundary
inverse. We prove an approximation to the **actual scattered field**
first. Finite coefficient identification is a consequence, not a
premise. Only a fixed-collar small-weight inverse is used.

### 9.1. Actual outgoing layer and its polynomial norm

Choose a fixed sufficiently small b>0 uniformly over the family.
On the periodic cylinder C_b={(s,t): 0<t<b} use the exact P_K of
section 2 and real measure ds dt. The actual scattered layer is

~~~
s_c(s,t)=- integral_boundary(B)
  (i/4)H_0^(1)(K sqrt((X(s)+omega t nu(s)-X(v))^2)) q(v)dv,
q=partial_nu U,  U=exp(iK alpha.x)+s_ext.                     (55)
~~~

The square root has positive imaginary part. Native
0cd40f0fda527b7d, proof section 3, attaches this layer to the
physical scattered solution and its one-sided traces. Native
51d952a7eaff5c6e, conclusion (2), gives ||q||_2<=CK. For clarity,
the parts of this attachment needed here are as follows. With
v=X(s)-X(v'), convexity gives v.nu(s)>=0, and

~~~
Im[(v+omega t nu(s))^2]=sqrt(3)(t v.nu(s)+t^2/2)>0.
~~~

On any fixed closed positive normal interval the square root has
uniformly positive imaginary part. The outgoing Hankel expansion
and its fixed derivatives, integrated against the complete source,
give C_r K^(m_r)exp(-cK) bounds there. The layer satisfies
P_K s_c=0, has bottom trace -p(s,0), and
omega^(-1)partial_t s_c|_0=partial_nu s_ext. The one-sided
trace assertion is the analytic-root factorization and Cauchy
integral argument in the cited native proof. It is used at fixed K,
not as a frequency-uniform Cauchy extension of boundary errors.
The actual layer is used only for comparison; it never defines
the proposed fields (41).

Let theta(t) equal one for t<=b/3 and zero for t>=2b/3, and put
W_K=theta s_c. Its bottom trace is -p, its top trace is zero, and
P_K W_K=[P_K,theta]s_c is exponentially small with each fixed
derivative. We shall use the loose bounds

~~~
||W_K||_(H^(r+2)(C_b)) <= C_r K^(3r+4),  r=0,1,... .        (56)
~~~

Here is the full mapping argument needed both for (56) and for
the comparison. For zero-Dirichlet periodic u, integration gives

~~~
B(u,u)= integral A(P_Ku) conjugate(u)
      = integral [omega^(-2)A|u_t|^2+A^(-1)|u_s|^2-K^2A|u|^2],
-Im B(u,u)=(sqrt(3)/2) integral [(1+kappa t)|u_t|^2
                  +kappa t|A|^(-2)|u_s|^2+K^2 kappa t|u|^2]. (57)
~~~

Splitting the normal interval at t=K^(-2/3), using u(0)=0
on the first part, gives
||u_t||_2^2+K^2 kappa_min ||sqrt(t)u||_2^2
>=cK^(4/3)||u||_2^2. Taking imaginary and then real parts of
(57) yields

~~~
||u||_2<=CK^(-4/3)||P_Ku||_2,
||u_t||_2<=CK^(-2/3)||P_Ku||_2,
||u_s||_2<=CK^(-1/3)||P_Ku||_2,
||u||_H2<=CK^(2/3)||P_Ku||_2.                               (58)
~~~

Existence is included: the form (i+cK^(-2/3))B is coercive
for small fixed c>0. Its negative mass and normal terms are
absorbed by (57) and the scale inequality; its remaining
tangential term is positive. Lax--Milgram gives the inverse.
For the H2 bound, multiplication of the principal divergence
form by exp(i*pi/3) makes both principal coefficients uniformly
accretive. Fixed-collar Dirichlet elliptic regularity gives
||u||_H2<=C(||P_Ku||_2+(1+K^2)||u||_2).

Let phi=phi_K(s) be real, smooth, periodic, and satisfy

~~~
|phi'|<=gamma N, |phi''|<=C gamma N^2,
|partial_s^l phi|<=C_l gamma N^l, l>=1.                     (59)
~~~

The exact conjugation formula is

~~~
e^phi P_K e^(-phi)=P_K+B_phi,
B_phi=2A^(-2)phi' partial_s
       +A^(-1)partial_s(A^(-1)phi')-A^(-2)(phi')^2.          (60)
~~~

By (58), ||B_phi P_K^(-1)||_(2->2)<=C gamma+o(1).
Choose gamma>0 small, then K large, to make this at most 1/2.
The sign and maximum size of phi do not enter this bound.
Neumann inversion and (58) give the conjugated H2 bound.
For every fixed integer r>=0 the following looser bound suffices:

~~~
||e^phi u||_(H^(r+2))
 <= C_r K^(2r+2)||e^phi P_Ku||_(H^r).                       (61)
~~~

To check derivatives, write the conjugated operator as
P^0-K^2+b_1 partial_s+b_0, with P^0 the fixed elliptic
principal operator. Its coefficients obey
||b_1||_(C^l)<=C_l N^(l+1) and
||b_0||_(C^l)<=C_l N^(l+2). Apply the usual H^(r+2)
Dirichlet estimate for P^0. For r>=1 all lower terms contain
at most H^(r+1) norms, bounded at the preceding induction step.
A term with l differentiated coefficients has a power at most
N^(l+2) and a norm of order at most r-l+1; K^(2r+2)
exceeds each resulting power. The base case is the H2 Neumann
bound. This proves (61). The tangential variable is periodic
and there are no corners. No uniform-in-r estimate is asserted.

To obtain (56), lift the bottom trace by
ell_K=-rho(Kt)p(s,0), with rho supported in [0,2] and rho(0)=1.
Then ||P_K ell_K||_H^r<=C_rK^(r+2). Apply (61) with phi=0
to W_K-ell_K. This derives the actual polynomial bound from
the complete outgoing source rather than assuming it from
the word "outgoing."

### 9.2. A larger logarithmic buffer identifies the actual field

Fix a wall derivative order r>=2 and final accuracy M>0.
Let D_0 be the constant D in sections 7--8, increased as needed
for their overlap estimates. The target patch is
I_0={|s|<=2D_0 logK/N}; set B_0=2d_max D_0+1, so
e^(N Gamma)<=K^B_0 there. Choose a second fixed D_1>2D_0.
Construct (41) on |s|<=2D_1 logK/N. No creeping matching is
demanded on this enlarged illuminated buffer.

Let zeta_K be one for |s|<=D_1 logK/N, zero for
|s|>=2D_1 logK/N, and a fixed rescaled smooth cutoff between.
Its l-th derivative is bounded by C_l(N/logK)^l. For large K
its support is inside one chart. Let S_app be (41)'s scattered
field with finite order J and normal-cutoff constant H. The
exact lift is retained:

~~~
S_app(s,0)=-p(s,0),
S_app(s,t)=0 for t>=2H N^(-2)(logK)^(2/3)+2/K.              (62)
~~~

On this larger interval, Taylor's formula for the exact
operator and (32)--(35) give, for each fixed r,

~~~
||P_K S_app||_H^r
 <= C K^(r+2)(logK)^P
       [K^(-(J+1)/3)+K^(-c_J H^(3/2))],
||S_app||_(H^(r+2)) <= C K^(r+3)(logK)^P.                  (63)
~~~

The norms are over this interval times (0,b). The first
bound includes the boundary lift and every normal-cutoff
commutator. Each physical derivative costs at most K, and
the second-order operator at most K^2. The finite coefficients
have polynomial tangential growth and normal exponential
decay. Thus the K exponent in the second bound is independent
of J,D_1; only constants, logarithmic powers and the threshold
depend on these fixed choices. The full incident plane is
never Taylor-expanded in the illuminated complex bulk. Only
its modulus-one boundary value is expanded in the lift.

Take the periodic distance from a 2/N enlargement of I_0 and
smooth it with a nonnegative kernel supported within 1/N.
Call the result d_K. It vanishes on I_0; its first derivative
is at most one and its l-th derivative is O(N^(l-1)).
Set phi=-gamma N d_K. It satisfies (59), is nonpositive,
and is zero on I_0. On the support of derivatives of zeta_K,

~~~
e^phi<=C K^(-gamma(D_1-2D_0)).                              (64)
~~~

This distance is a localization weight, not the physical
curvature action and not a choice between propagation phases.

Define E_K=zeta_K(W_K-S_app), extended periodically by zero.
Both its bottom and top traces vanish exactly. Its forcing is

~~~
P_K E_K=zeta_K([P_K,theta]s_c-P_K S_app)
             +[P_K,zeta_K](W_K-S_app).                    (65)
~~~

Use (56),(63),(64), the exact commutator (49), and their
derivatives through order r. Derivatives of the weight cost
fixed powers of N. Once all choices are fixed, each fixed
logarithmic power is bounded by K. A deliberately oversized
common exponent C_r=6r+10, independent of J,D_0,D_1,H, gives

~~~
||e^phi P_K E_K||_H^r <= C K^C_r [K^(-(J+1)/3)
       +K^(-c_J H^(3/2))+K^(-gamma(D_1-2D_0))+exp(-cK)].    (66)
~~~

For instance the actual cutoff term uses the H^(r+1) norm
bounded by (56), at most K^(r+2) for differentiated cutoffs,
and K^r for differentiated weight; the product is at most
K^(5r+6). The approximate-field term has a smaller power.
The last term is supported at fixed positive normal distance,
where the exact layer controls every derivative directly.

Set L=M+B_0+2r+2+C_r+6. Choose, in this order,

~~~
gamma(D_1-2D_0)>L,
(J+1)/3>L and all finite-order requirements of section 7,
c_J H^(3/2)>L and all normal-tail requirements of sections 7--8.
~~~

These choices are acyclic. The power C_r does not depend on
the later choices J,H. Then (61),(66), and phi=0 on I_0 give

~~~
||s_c-S_app||_(H^(r+2)(I_0 x (0,b/3)))
                                      <=C K^(-M-B_0-5).   (67)
~~~

This is the actual source comparison. It uses no ER/DGS
coefficient, unknown launch constant, time-frequency limit,
or rotation of a smooth parametrix remainder. The exact layer
has already put the actual solution on the required contour.

### 9.3. Wall derivatives and all finite coefficients

The fixed-cylinder trace inequality gives
||partial_s^a partial_t E_K|_0||_2<=C||E_K||_H^(r+2)
for a<=r. Apply it globally to e^phi E_K, which equals E_K
with all derivatives on I_0. Since the physical action is at
most K^B_0, (67) yields

~~~
sum_(a=0)^r K^(-a)
 ||e^(N Gamma)partial_s^a[
 omega^(-1)K^(-1)partial_t(p_c+S_app)|_0-w_actual]||_2
                                                    =O(K^(-M)), (68)
w_actual=K^(-1)partial_nu U.
~~~

All carrier derivatives are included, at cost K rather than N.

The bulk comparison also identifies the finite rescaled
scattered coefficients. On any fixed compact set of real sigma
and y>=0, remove E_g and set s=epsilon sigma, t=epsilon^2 y.
Use (67) with sufficiently high r,M, Sobolev embedding and the
chain rule. Every finite carrier/rescaling power is absorbed.
The normal cutoff is one there for large K. A lift at
truncation order J has size epsilon^(J+1) and its b-th scaled
normal derivative costs at most epsilon^(-b). Taking J larger
than the desired coefficient and derivative orders makes it
invisible at those orders. Thus

~~~
E_g^(-1)s_c(epsilon sigma,epsilon^2 y)
                    ~sum_(j>=0)epsilon^j S_j(sigma,y)      (69)
~~~

means every fixed finite expansion with every fixed finite
derivative on compact sets. These are precisely (32)--(33)'s
coefficients. They satisfy the same boundary loads and forced
equations, are tempered on the entire real tangential axis,
and select the decaying real-frequency normal solution.
This is a conclusion for scattered coefficients. The total
incident-plus-scattered field is not placed in L2 on the
illuminated normal half-line.

Here is uniqueness in that class. Subtract two hierarchies and
induct on j. The first difference V has zero boundary trace
and L_0V=0. It is tempered in sigma with values in L2_y; the
normal regularity in (35) allows the equation to be tested on
each eigenfunction. Each coefficient solves
v_n'+zE_n v_n=0, hence v_n=C_n exp(-zE_n sigma).
Its positive decay rate makes a nonzero such function
non-tempered at minus infinity. All C_n vanish, and completeness
gives V=0. In Fourier language q/omega misses the positive
Dirichlet spectrum, and the polynomial resolvent bounds of
section 5 permit multiplication of tempered distributions.
This supplies the growth-class part of real-frequency
uniqueness, not just a pointwise ODE argument.

Put G_j=p_j+S_j and Q_j^P=omega^(-1)partial_y G_j(sigma,0).
Expanding the exact plane at the wall, (69) implies

~~~
epsilon^(-1)E_g^(-1)w_actual ~sum_(j>=0)epsilon^j Q_j^P.
~~~

Separately expand the actual finite ER/DGS boundary sum at
s=epsilon sigma and call its coefficients Q_j^F. Its
arbitrary fixed-order real-wall remainder, with all fixed
derivatives, and the smooth coefficient Taylor expansions give
a second expansion of the same actual quantity on every compact
sigma interval. Power asymptotic expansions have unique
coefficients: subtract, divide by the first unremoved power,
and let epsilon tend to zero. Inductively,

~~~
Q_j^P=Q_j^F on R for every fixed j>=0,                       (ID_J)
~~~

including all finite derivatives. Arbitrary compact intervals
cover R. No uniform all-sigma expansion at finite K is being
asserted; the coefficient functions are globally defined and
are identified on each compact set.

Finally use the actual ER09/DGS remainder to a sufficiently
high fixed order. Relative to the incident factor it has
bounds C K^(-T+a/3) for arbitrarily large fixed T. Restore
the incident factor and multiply the a-th derivative by
K^(-a); the bound is then C K^(-T). Take T>M+B_0+2.
Combining with (68) proves exactly

~~~
sum_(a=0)^r K^(-a)
 ||e^(N Gamma)partial_s^a[
 omega^(-1)K^(-1)partial_t G_g|_0-w_Fock,L]||_2
                                                    =O(K^(-M)). (54)
~~~

No uncontrolled remainder is differentiated. Equations
(48)--(50) remain the complete overlap and commutator consumer.

### 9.4. The old free launch fails the new buffer bound

The earlier local ambiguity remains valid in its stated scope.
For an integer r_*>0 one can add to G_g and C_g a corrected
homogeneous field whose leading term is

~~~
a epsilon^(r_*)E_g exp(-zE_1 sigma)Ai(cy-a_1), a!=0.         (70)
~~~

It preserves the old local homogeneous boundary condition,
normal decay and overlap difference, while changing the
normalized wall current by
a omega^(-1)c Ai'(-a_1)epsilon^(r_*+1)E_g exp(-zE_1 sigma).
On a fixed sigma interval its wall L2 norm is a nonzero
constant times K^(-r_*/3-1/2).

The new proof additionally uses (63)'s polynomial bound on an
arbitrarily enlarged illuminated buffer, with a K exponent
independent of buffer width. At sigma=-D_1 logK, (70) is
K^(-r_*/3+d_1D_1). Choose the small inverse slope gamma below
the uniform positive minimum of d_1. Its backward exponential
then overcomes the distance attenuation in (64). Its cutoff
commutator cannot be made small by increasing D_1 as in (66).
Thus (70) fails the precise added hypothesis, where actual
polynomial source control and the tempered hierarchy enter.

### 9.5. Source and remainder ledger for this alternative

* The actual source is the complete layer (55) for the original
  coefficient-one plane. Its fixed positive normal cutoff has
  error O(K^m exp(-cK)), with every finite derivative.
* Metric and boundary Taylor errors have the factor
  K^(-(J+1)/3), with their physical derivative costs in (63).
  Finite J follows the target, derivative order and buffer.
* The normal cutoff has factor K^(-c_J H^(3/2)); its derivatives
  appear in (63),(66). The incident normal complement is still
  treated by (47), not removed.
* The tangential cutoff is paid by (64)--(66) against the actual
  polynomial norm. It is not declared smoothing.
* The ER/DGS remainder stays on the real wall in (54), after
  actual source attachment has already been proved.
* No MT smoothing kernel, almost-analytic extension in physical
  normal position, three-dimensional Kirchhoff theorem, or
  time-cutoff Fourier limit is used as a premise. The relevant
  positive MT mechanisms retain their narrower source scope.

Therefore (69) gives the finite-class identification, and
(54) together with (41),(46),(48) gives the full local section
8(a)--(c) candidate. This is an **unverified author proof**,
awaiting independent audit and the authorized gate.
