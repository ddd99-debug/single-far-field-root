# Complete translation proof and derivative-exchange bounds

All wavenumbers in this proof equal 1. The Hankel choice is h^(1), with
exp(+i r) outgoing convention. The surface basis is the unnormalized
Legendre basis, P_n(1)=1, not orthonormal spherical harmonics.

## 1. Basic identities and their normalizations

The finite Hankel expression and regular Bessel series are

    h_l(z)=exp(i z) sum_{q=0}^l i^(q-l-1) A_lq z^(-q-1),
    A_lq=(l+q)!/[2^q q!(l-q)!],                        (1.1)

    j_l(z)=sum_{p=0}^infinity
             (-1)^p z^(l+2p)/[2^p p!(2l+2p+1)!!].    (1.2)

Here (-1)!!=1. These are the standard normalizations in DLMF 10.49.1,
10.49.6 and 10.53.1. In particular (1.1) gives

    h_0(z)=-i exp(i z)/z,
    h_1(z)=-exp(i z)(1+i/z)/z.

For an algebraic check of all orders, the factorial coefficients satisfy,
for l>=1,

    A_{l+1,q}=(2l+1)A_{l,q-1}+A_{l-1,q}

with out-of-range coefficients zero. Substitution in (1.1) gives the
standard three-term Hankel recurrence starting at h_0,h_1. The factorial
identity A_{l+1,q}=A_lq+(l+q)A_{l,q-1} likewise gives

    h_l'(r)=l h_l(r)/r-h_{l+1}(r),       l>=0.         (1.3)

Both identities can also be checked by putting the stated factorials
over a common denominator. Thus induction in (1.3) gives the exact
radial differentiation identity

    [(1/r)d/dr]^m h_0(r)=(-1)^m r^(-m)h_m(r).        (1.4)

Indeed differentiate r^(-m)h_m(r) and use (1.3); the two terms involving
m r^(-m-1)h_m cancel. This establishes the Rayleigh identity with its
sign for every m, not only m=1. The same first-derivative identity holds
for j_l (DLMF 10.51.2), and can also be verified term by term in (1.2).

The real spherical functions solve

    f''+2f'/r+[1-l(l+1)/r^2]f=0.

Their Wronskian is W(j_l,y_l)=1/r^2 and consequently
W(j_l,h_l)=i/r^2. One direct normalization check is that the ODE gives
W'= -2W/r, while their leading real-axis large-r terms are
j_l=sin(r-l*pi/2)/r+O(r^-2) and
y_l=-cos(r-l*pi/2)/r+O(r^-2), fixing the constant to 1. These leading
terms follow from (1.1) and h_l=j_l+i y_l. In particular real j_l and
y_l cannot vanish simultaneously at any positive r. Hence h_m(a_j)!=0.
This check agrees with DLMF 10.50.1 and does not assume that j_m(a_j)
itself is nonzero.

## 2. Uniform all-l bounds, including every fixed R derivative

Fix a>0 and a real reference separation R_0>a. Choose delta>0 such that
b=R_0-delta>a, and put B=R_0+delta. For complex z with
|z-R_0|<=delta, we have b<=|z|<=B.

From (1.2), for 0<=r<=a,

    |j_l(r)| <= r^l/(2l+1)!!
                  * exp(r^2/[2(2l+3)])
              <= exp(a^2/6) a^l/(2l+1)!!.            (2.1)

For (1.1), the last coefficient A_ll=(2l-1)!!. If 0<=d<=l, cancellation
of factorials gives

    A_{l,l-d}/A_ll
      = (1/d!) product_{t=0}^{d-1} [2(l-t)/(2l-t)]
      <= 1/d!.                                      (2.2)

The empty product equals 1, so this also covers l=d=0. Consequently

    |h_l(z)| <= exp(|Im z|+|z|) (2l-1)!! |z|^(-l-1).

The standard real-interval bound |P_l(mu)|<=1, mu in [-1,1], then yields

    |(2l+1) j_l(r) h_l(z) P_l(mu)|
      <= C_0 (a/b)^l,
    C_0=exp(a^2/6+delta+B)/b.                        (2.3)

The double-factorial ratio has canceled exactly; no l-dependent
constant is hidden in C_0. This is an absolutely summable geometric
majorant, uniform in the stated r,mu,z ranges.

Each term is holomorphic in z on this disk. The Cauchy estimate on its
boundary gives, for every fixed integer p>=0,

    |(2l+1)j_l(r)partial_R^p h_l(R_0)P_l(mu)|
       <= p! delta^(-p) C_0(a/b)^l.                 (2.4)

Equivalently, uniform convergence on a slightly larger disk gives a
locally uniformly convergent holomorphic sum whose derivatives are the
termwise sums. Thus every fixed finite number of R derivatives can be
interchanged with the complete l series. The argument works locally
around every R_0>a. Constants are not claimed uniform as m tends to
infinity or as the separation margin shrinks to zero.

For the radial derivative needed later, fix 0<r_min<=r<=a. The identity
j_l'=l j_l/r-j_{l+1} and (2.1) replace the right side of (2.3) by at
most C(l+1)(a/b)^l. This is again summable. Applying the same complex-z
argument also permits the mixed radial derivative and any fixed finite
number of R derivatives. Angular derivatives are not needed for the
surface-coefficient or radial-derivative assertions.

## 3. The base h_0 addition formula, with its coefficient derived

We prove

    h_0(|x-R e_z|)
       =sum_{l=0}^infinity (2l+1)j_l(r)h_l(R)P_l(mu),
       r=|x|<R, mu=x_z/r.                            (3.1)

First, distributionally,

    (Delta+1)h_0(|x-R e_z|)=4*pi*i delta_{R e_z}.     (3.2)

For normalization, Delta(1/|x|)=-4*pi delta_0 follows by integration
of its normal derivative on a small sphere. The pointwise Helmholtz
equation holds away from zero and exp(i|x|)/|x| has the same 1/|x|
singular coefficient. Multiplication by -i gives (3.2).

Let f_l(r) be the Legendre coefficient of the left side of (3.1),
namely (2l+1)/2 times its integral against P_l on [-1,1]. Projection of
(3.2) onto P_l gives

    (r^2 f_l')'+[r^2-l(l+1)]f_l
        =i(2l+1)delta_R.                            (3.3)

Here the squared L2 norm of P_l on the sphere is 4*pi/(2l+1), and its value at
the north pole is 1. These are exactly the two angular normalization
factors in (3.3). The angular projection can be justified distributionally
by testing with a smooth compactly supported radial factor times P_l.

The kernel is smooth at the target center, so f_l is a constant multiple
of the regular solution j_l for r<R. The large-r outgoing condition
selects a constant multiple of h_l for r>R. Across r=R, (3.3) imposes
continuity and the flux jump

    R^2[f_l'(R+)-f_l'(R-)]=i(2l+1).

These matching conditions also follow directly by integrating (3.3);
a jump in f_l would produce a delta derivative, which is absent. The
projected kernel is locally integrable, and its smooth homogeneous
radial forms on either side have finite limits at the positive radius R.
The Wronskian in Section 1 is nonzero, so the unique matched solution is

    f_l(r)=(2l+1)j_l(min(r,R))h_l(max(r,R)).          (3.4)

Indeed its derivative jump is (2l+1)W(j_l,h_l)(R), giving (3.3) exactly.

For fixed r<R, the right side of (3.1) converges uniformly by (2.3) and
has precisely these Legendre coefficients, by their usual orthogonality
integral 2/(2l+1) on [-1,1]. Completeness of the Legendre polynomials
(equivalently, density of polynomials in continuous functions on this
compact interval) shows equality in L^2, and continuity makes equality
pointwise. The r=0 value follows by continuity from (1.2).

As an independent primary-source normalization check, combine NIST DLMF
10.60.1 and 10.60.2 with u=R, v=r, cos(alpha)=mu and
w=sqrt(R^2+r^2-2Rr mu). Their real-argument condition is r<R. Their
sine formula plus i times their spherical-y sum is exactly
sin(w)/w-i cos(w)/w=h_0(w), confirming (3.1). No extra i, 4*pi,
or source-degree factor is missing.

## 4. Solid harmonic differentiation in the center variable

The Legendre coefficients in the statement follow by expanding Rodrigues'
formula P_m(t)=(2^m m!)^(-1)d^m/dt^m (t^2-1)^m. Define its homogeneous
solid harmonic polynomial

    H_m(y)=|y|^m P_m(y_z/|y|)
           =sum_j c_mj y_z^(m-2j)(y dot y)^j.        (4.1)

This is a polynomial, including at y=0, homogeneous of degree m.
The Legendre ODE shows Delta H_m=0: the polar-coordinate Laplacian
equals |y|^(m-2) times
m(m+1)P_m+[(1-t^2)P_m''-2t P_m'], which vanishes.

We now prove the radial solid-harmonic differential identity rather
than appealing to an unspecified normalization of Hobson's formula.
For any homogeneous harmonic polynomial H of degree m, write
H(y)=C_{i_1...i_m}y_{i_1}...y_{i_m}, with C symmetric. Harmonicity
says every contraction of a pair of indices in C is zero. If f(r) is
smooth for r>0, put F(s)=f(sqrt(s)). In m derivatives of F(y dot y),
the term in which every derivative hits F is

    2^m F^(m)(y dot y)y_{i_1}...y_{i_m}.

Every other term contains a Kronecker delta joining at least two of
these derivative indices: it arises when a derivative hits one of the
existing y factors. After contraction with C all such terms vanish.
Therefore

    H(partial_y) f(|y|)
       =H(y)[(1/r)d/dr]^m f(r),     r=|y|>0.        (4.2)

The cases m=0 and m=1 are included. There is no additional m!, double
factorial or phase factor in (4.2).

Apply this identity to y=c-x and f=h_0, differentiating with respect
to the full three-dimensional center c. By (1.4) and the parity of
the homogeneous polynomial,

    H_m(partial_c)h_0(|x-c|)
      =H_m(c-x)(-1)^m h_m(rho)/rho^m
      =h_m(rho)P_m((x_z-c_z)/rho),   rho=|x-c|.      (4.3)

The (-1)^m from the radial raising operator cancels the (-1)^m from
reversing x-c to c-x. The source polar direction in (4.3) is always
the fixed global +e_z direction.

On the other hand, (4.1) gives the constant-coefficient operator

    H_m(partial_c)=sum_j c_mj
                     partial_{c_z}^{m-2j} Delta_c^j. (4.4)

For c!=x, the kernel solves Delta_c h_0=-h_0. All these derivatives
commute on its smooth region. Apply that equation in (4.4) first,
and only then restrict c=R e_z. The result is

    [H_m(partial_c)h_0(|x-c|)]_{c=R e_z}
       =L_m(partial_R)h_0(|x-R e_z|).               (4.5)

It is essential that (4.5) concerns a center-Helmholtz solution. The
statement H_m(partial_c)=L_m(partial_R) is not an operator equality
on arbitrary functions of c. In particular one must not restrict to
the axis and then simply discard the transverse center derivatives.

## 5. Applying the differential polynomial and projecting

Apply the finite operator L_m(partial_R) to (3.1). The termwise
operation is rigorously allowed by (2.4) for each of its degrees.
Equations (4.3)--(4.5) yield

    h_m(rho)P_m(mu_s)
      =sum_l (2l+1)j_l(r)L_m(partial_R)h_l(R)P_l(mu).

Divide by the nonzero h_m(a_j) to prove (T1). In applying partial_R,
a_j and the source surface amplitude are held fixed. At r=a_i the
strict gap hypothesis gives a_i<R, and also rho>=R-a_i>a_j, so the
entire target sphere is in the physical exterior of the source sphere.

Uniform convergence permits integration against P_l. The orthogonality
normalization gives (T2). Thus multiplication by b_m produces b_m T_lm,
with no extra 2m+1, phase or 4*pi factor. The regular expansion coefficient
before multiplication by j_l(r) is (2l+1)L_m h_l(R)/h_m(a_j); it is
important to distinguish it from the target surface coefficient T_lm.

The radial derivative exchange in Section 2 gives the stated formula
with j_l'(a_i). Neither derivation divides by j_l(a_i), so zeros of
the target regular Bessel function cause no exceptional case.

## 6. Source below the target and the parity factor

Let f_m^- denote the same source surface mode centered at -R e_z,
again with its polar axis along global +e_z. Direct substitution and
P_m(-t)=(-1)^m P_m(t) give

    f_m^- (x)=(-1)^m f_m^+(-x).                     (6.1)

Changing x to -x leaves r fixed and replaces target mu by -mu.
Apply the target Legendre parity P_l(-mu)=(-1)^l P_l(mu) in (T1).
Equation (6.1) yields the factor (-1)^(l+m), proving (T3). Radial
differentiation keeps this parity factor. Reversing one of the local
polar-axis conventions would change the corresponding parity rule;
the stated rule is for the common fixed +e_z convention only.

## 7. Finite Gaussian-rational evaluation and exact low-order checks

Since c_mj already has sign (-1)^j, the coefficients of L_m are
positive rational numbers. In particular,

    L_0=1,                    L_1=D,
    L_2=(3D^2+1)/2,           L_3=(5D^3+3D)/2,
    L_4=(35D^4+30D^2+3)/8.

Write h_l=exp(iR)Q_l(R) using the finite Laurent polynomial in (1.1).
One ordinary derivative acts as

    d/dR[exp(iR)Q]=exp(iR)(iQ+Q').                  (7.1)

Repeated application and the exact rational coefficients of L_m give
a finite Laurent polynomial Q_lm such that

    L_m(partial_R)h_l(R)=exp(iR)Q_lm(R).             (7.2)

All its coefficients are exact pairs of rational real and imaginary
parts. Functions lm_coefficients, hankel_laurent,
differentiate_exp_laurent and translation_numerator in diagnostic.py
implement precisely (1.1) and (7.1)--(7.2) using Fraction objects. No
finite differences or angular quadrature enter these coefficient
constructions. Exponentials, divisions, j_l values and final products
still need controlled evaluation when used in a rigorous certificate.

Two analytic checks of the sign are useful. At x=0, (4.3)--(4.5)
give L_m(D)h_0(R)=(-1)^m h_m(R), agreeing with the fact that the
origin lies at the south pole as seen from the upper source. At m=1,
the left side is h_0'(R)=-h_1(R), consistent with that value. At m=2,
(3h_0''+h_0)/2=3h_1/R-h_0=h_2, using the recurrence. These checks
are consequences of, and consistent with, the all-order proof.

## 8. Precisely what has been established

The proof establishes each exact transfer entry for every pair l,m
and the full regular expansion in l for each fixed source mode m,
including the derivative exchanges needed for target radial traces.
Finite linear combinations of source modes follow by linearity. An
infinite sum over source modes requires its own convergence or operator
norm argument and is not silently interchanged here.

The numerical Gauss comparisons are independent diagnostics for finite
orders and specified geometries; their errors do not enter this proof.
No conclusion is drawn here about full-system inversion, infinite-source
tails, a normal-trace root, or an exact same-far-field obstacle pair.
