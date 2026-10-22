We use the following standard form of the joint spectral theorem for bounded commuting selfadjoint operators: if T_1,T_2,T_3 are commuting bounded selfadjoint operators on a complex Hilbert space, there is a projection-valued Borel measure E on their joint spectrum in R^3 with T_j=integral omega_j dE, and h(T)=integral h(omega)dE for polynomials h. A polynomial relation among the T_j holds on the support of E. We also use the Radon--Nikodym theorem for finite measures and the uniform density of sphere polynomials in C(S^2). These foundational functional-analysis results are the only representation results used below. No a priori distribution or measure representation for L is used.

1. A bounded multiplication representation on the vanishing ideal.

On I_d define <R,S>=L(conjugate(R)S), with the first slot conjugate linear. Hermitian symmetry follows from the assumption on L. Nonnegativity on the diagonal implies the Cauchy--Schwarz inequality, by applying nonnegativity to R+zS for z in C. Quotient by the null space and complete to a Hilbert space H. For each coordinate omega_j and R in I_d,
  0 <= L(omega_j^2 |R|^2) <= L(|R|^2).
Indeed omega_j R belongs to I_d, and
  |R|^2-omega_j^2|R|^2=sum_{l!=j}|omega_l R|^2
as functions on S^2. Thus multiplication by omega_j preserves the null space and defines a contraction T_j on H. On the dense quotient of I_d,
  <R,T_j S>=<T_j R,S>.
Its bounded extension is selfadjoint. The three operators commute and satisfy sum_j T_j^2=I_H. Their joint spectral measure E is therefore supported on S^2.

Set u_j(omega)=omega_j-d_j and xi_j=[u_j] in H. Define finite matrix-valued measures
  tau_ij(B)=<xi_i,E(B)xi_j>
for Borel B in S^2. For every polynomial h,
  integral h d tau_ij=L(u_i u_j h).                         (1)
The right side is symmetric in i,j and is real when h is real. Polynomial density and uniqueness for finite measures imply that each tau_ij is real and tau_ij=tau_ji. For every complex vector z, the measure sum_ij conjugate(z_i)z_j tau_ij is positive, since its value on B is the squared norm of E(B)sum_j z_j xi_j. Let eta=sum_j tau_jj, a finite positive measure.

2. The matrix measure has rank one away from d.

The polynomial identities u_l u_i=u_i u_l give
  (T_l-d_l)xi_i=(T_i-d_i)xi_l.
After pairing against E(B)xi_j and using the spectral theorem, this says
  u_l tau_ij=u_i tau_lj                                   (2)
as measures. Every tau_ij is absolutely continuous with respect to eta: for an eta-null B, all E(B)xi_j are zero, so every tau_ij(B) is zero. Write tau_ij=M_ij eta. The matrix M is real symmetric positive semidefinite with trace 1 at eta-almost every point. The finitely many identities (2) hold pointwise outside a common eta-null set.

For omega!=d, write u=omega-d and g=|u|^2>0. Choose an index s with u_s!=0. Equation (2) gives M_ij=(u_i/u_s)M_sj. Symmetry then gives M_sj=(u_j/u_s)M_ss. Consequently M=alpha u u^T, and trace M=1 gives alpha=1/g. It follows that, off d,
  tau_ij=u_i u_j nu,   where dnu=(1/g)deta.                (3)
This defines a positive Borel measure, finite on each set a positive distance from d, and
  integral g dnu=eta(S^2\{d})<infinity.                   (4)

Let Q_ij=tau_ij({d}). This is a real symmetric positive semidefinite matrix. The identity
  sum_j (omega_j+d_j)u_j=|omega|^2-|d|^2=0
gives sum_j(T_j+d_j)xi_j=0 in H. Apply E({d}); this gives sum_j d_j E({d})xi_j=0. Pairing with E({d})xi_i proves Qd=0. Combining (3) and this definition,
  tau_ij=u_i u_j nu+Q_ij delta_d.                         (5)

3. Reconstruction of the functional.

Let F be an ambient polynomial representing f in A. Taylor's formula with integral remainder is an exact polynomial identity
 F(d+u)=F(d)+sum_j partial_j F(d)u_j+sum_ij u_i u_j H_ij(u),
where
 H_ij(u)=integral_0^1(1-s)partial_i partial_j F(d+su)ds
is a polynomial and H_ij(0)=(1/2)partial_i partial_j F(d).
Put a_j=L(u_j), a real vector. Apply L and then (1),(5):
 L(f)=a.grad F(d)+(1/2)Q:D^2 F(d)
  +integral [F(omega)-F(d)-grad F(d).u] dnu.              (6)
The last integral is absolutely convergent: its integrand is bounded by a constant depending on F times g on the compact sphere, and (4) applies.

Apply (6) to F(x)=|x|^2-1, whose restriction to S^2 is zero. This yields
  2d.a+tr Q+integral g dnu=0.                            (7)
Let b=Pi a and r=d.grad F(d). The intrinsic gradient equals Pi grad F(d). On tangent vectors the intrinsic Hessian is the restriction of D^2F(d)-r I_3. Since Qd=0,
  Q:D^2F(d)=Q:Hess_S f(d)+r tr Q.
Also d.u=-g/2 on S^2. Substitution in (6) shows that all terms proportional to r have coefficient
  d.a+(1/2)tr Q+(1/2)integral g dnu,
which is zero by (7). The remaining terms are exactly the representation in the statement, written solely using f on the sphere.

For f in C^2(S^2), the compensated difference
 f(omega)-f(d)-grad_S f(d).(omega-d)
is bounded in absolute value by C_0 ||f||_{C^2} g, with a universal C_0. Near d this follows by a geodesic Taylor expansion; the tangent part of omega-d differs from the geodesic initial tangent displacement by O(dist(omega,d)^3). Away from d, g is bounded below and the estimate follows from the C^1 bound. Thus the same formula defines a C^2-bounded extension.

4. Uniqueness and converse.

For a triple in the representation, apply the formula to u_i u_j h, for a polynomial h. This function has value and gradient zero at d. Its tangent Hessian there equals the symmetrized tensor of Pi e_i and Pi e_j times h(d), so the result is
  L(u_i u_j h)=Q_ij h(d)+integral u_i u_j h dnu.           (8)
Each measure on the right is finite, by |u_i u_j|<=g and the weighted integrability of nu. Polynomial density determines these measures uniquely from L. Summing i=j recovers g nu off d and tr Q at d, and the individual atoms recover every Q_ij. Division by g>0 off d recovers nu. Finally b=Pi(L(u_1),L(u_2),L(u_3)), as follows either from (6)--(7) or by testing the intrinsic formula on the coordinate functions. This proves uniqueness.

Conversely let b,Q,nu satisfy the stated hypotheses. The formula is linear, Hermitian, vanishes on 1, and is well defined on sphere functions by absolute convergence. If R(d)=0, then |R|^2 has zero value and gradient at d, and
  (1/2)Q:Hess_S |R|^2(d)
     =sum_ij Q_ij conjugate((grad_S R)_i)(grad_S R)_j>=0.
Its jump integral is integral |R|^2 dnu>=0. This proves conditional positivity. No continuity in the uniform norm is needed.

5. The exact detector and its boundedness criterion.

Write t=(1+d.omega)/2. At d, t=1, grad_S t=0 and Hess_S t=-(1/2)Pi. Hence for N>=0,
 grad_S P_N(d)=0,  Hess_S P_N(d)=-(N/2)Pi.
The formula for L(P_N) follows. The integral is finite for fixed N because
  0<=1-t^N<=N(1-t)=Ng/4.
Both terms of -L(P_N) are nonnegative and nondecreasing in N. If tr Q>0, the first grows linearly. A positive semidefinite Q with trace zero is zero. On S^2\{d}, 0<=t<1, so monotone convergence gives
  limit_N integral(1-t^N)dnu=nu(S^2\{d}),
allowing infinity. This proves the stated boundedness criterion and finite limit, and also shows that b is not detected.

For completeness, the increments b_n=-L(P_{n+1})+L(P_n) have the Hausdorff moment representation
 b_n=(tr Q/4)+integral t^n(1-t)dnu.
Thus their representing finite positive measure on [0,1] is
 (tr Q/4)delta_1+t_*((1-t)nu).
In particular (-1)^r Delta^r b_n>=0 for all integers n,r>=0. This is the classical completely-alternating-sequence structure, here obtained directly from the full representation rather than assumed.

6. Uniform norm boundedness is stronger than bounded detectors.

Suppose |L(f)|<=C||f||_infinity for all sphere polynomials. Since ||P_N||_infinity=1, step 5 gives Q=0 and finite nu. The representation then becomes
 L(f)=integral [f-f(d)]dnu+beta.grad_S f(d),              (9)
where beta=b-integral Pi(omega-d)dnu. The measure term is bounded by 2 nu(S^2\{d})||f||_infinity.

If beta!=0, put e=beta/|beta|, a real unit tangent vector, and let T_n be the nth Chebyshev polynomial, defined by T_n(cos theta)=cos(n theta). For every odd n let f_n(omega)=T_n(e.omega). It has uniform norm at most one and
 grad_S f_n(d)=T_n'(0)e,
with |T_n'(0)|=n. Hence the drift term in (9) has absolute value n|beta|, whereas the integral term has absolute value at most 2nu(S^2\{d}). This contradicts the uniform bound as odd n tends to infinity. Therefore beta=0.

Conversely Q=0, finite nu, and beta=0 give the signed measure asserted in the statement. Its positive part is nu off d and its negative part is nu(S^2\{d})delta_d; the two are mutually singular. Polynomial density gives uniqueness of this representing signed measure. If L is nonzero then nu is nonzero, so its mass is positive and the atom at d is strictly negative.

7. The explicit undetected drift.

For the stated L_beta use Q=0, nu=sigma restricted off d, and b=beta, because integral Pi(omega-d)dsigma=0. This proves its algebraic properties. If a sphere polynomial R is nonzero and R(d)=0, continuity makes |R|^2 positive on a nonempty sphere open set, and therefore integral |R|^2 dsigma>0. The drift gives zero on |R|^2.

Rotational coordinates about d give dsigma=2pi d(d.omega), or 4pi dt for functions of t. Therefore
 integral P_N dsigma=4pi integral_0^1 t^Ndt=4pi/(N+1).
The drift vanishes on P_N, which gives L_beta(P_N)=-4pi N/(N+1). Formula (9) and the Chebyshev test show that L_beta has no uniform norm bound, hence no finite signed measure representation. This verifies the logical limitation using an abstract polynomial functional only; it constructs no Helmholtz shell or scattering pair.
