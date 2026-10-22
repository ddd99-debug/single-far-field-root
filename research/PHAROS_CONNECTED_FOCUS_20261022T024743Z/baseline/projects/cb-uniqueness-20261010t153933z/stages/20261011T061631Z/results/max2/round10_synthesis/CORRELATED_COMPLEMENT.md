# Exact complement/kernel elimination for the flattened two-wall operator

UNVERIFIED author derivation, round10. This is a continuation of the
actual B10--B13 flattened PDE, not an imported Fuchsian theorem and not
a claim of actual transverse convergence. It supplies an explicit
bounded homogeneous complement, an exact formal Schur equation retaining
all kernels, a quantitative analytic-radius-loss bound, and a convergent
resummation of the entire constant-coefficient radial subblock.

The data k,kappa,alpha,eta,zeta,a_1,a_2,epsilon,r and D,b are as in the
frozen formal candidate. Put c=cos(alpha), g(theta)=epsilon cos(r theta).
Only native predecessor 9186596065d1c965 is consumed; every additional
identity below is derived here. The frozen round9 candidate is not used
as an accepted premise.

## 1. Exact flattening, including all angular terms

In the original real normal variables X,Y put t=cX+zeta Y and

  u=Y-a_1 X^4,
  v=-zeta X+cY-a_2 t^4-g(theta)t^5.

The linear Jacobian is [[0,1],[-zeta,c]], with determinant zeta>0.
Its analytic inverse exists on a uniform sufficiently small polydisc
and theta strip: after multiplying by the inverse linear map, solve
the remaining equation as a contraction whose derivative is O(rho^3).
The contraction maps a smaller fixed polydisc into the larger one;
the geometric convergence of the analytic iterates gives an analytic
inverse, uniform in theta on a smaller strip. This does not use a
transverse solution or the leading order n.

For W(theta,u,v)=V(theta,X,Y), with primes NOW theta derivatives, define

  Q=4a_2 t^3+5g t^4, B=-g' t^5, h=(1-kappa X)^(-2),
  A_uu=1+16a_1^2 X^6,
  A_uv=c+4a_1 zeta X^3+4a_1 cQ X^3-zeta Q,
  A_vv=1+Q^2,
  b_u=-12a_1 X^2, b_v=-12a_2 t^2-20g t^3.

The exact equation is

 A_uu W_uu+2A_uv W_uv+A_vv W_vv+b_u W_u+b_v W_v+k^2W
 +kappa^2 h[W_theta,theta+2B W_theta,v+B^2W_vv-g''t^5W_v+W/4]=0. (C1)

To check the angular coefficient, the old fixed-X,Y derivative becomes
partial_theta+B partial_v. It annihilates t, hence applied to B gives
-g''t^5. This accounts for the entire first derivative term in its
square. Both walls become u=0 and v=0, so W belongs to the formal
ideal uv. The nonconstant transverse principal coefficients and every
mixed angular-normal term remain in (C1).

For convenient norms return only the LINEAR part to Euclidean variables:

  x=(cu-v)/zeta, y=u, z=x+iy, w=x-iy,
  W_tilde(theta,x,y)=W(theta,y,-zeta x+cy).

Thus W_tilde vanishes on the two STRAIGHT rays at angles 0 and alpha.
Let Phi_theta(x,y)=(X,Y) denote the actual nonlinear inverse. In these
variables the full operator is P=Delta_xy+mathscr R, where

  a_xx=(c^2 A_uu-2c A_uv+A_vv)/zeta^2+kappa^2h B^2/zeta^2,
  a_xy=(c A_uu-A_uv)/zeta, a_yy=A_uu,
  b_x=(c b_u-b_v)/zeta+kappa^2h g''t^5/zeta, b_y=b_u,

  P=a_xx partial_xx+2a_xy partial_xy+a_yy partial_yy
     +b_x partial_x+b_y partial_y
     -2kappa^2hB/zeta partial_theta,x
     +kappa^2h partial_theta,theta+k^2+kappa^2h/4.         (C2)

Every X,t,Q,B,h in (C2) is evaluated at Phi_theta(x,y). At zero,
(a_xx,a_xy,a_yy)=(1,0,1). The differences of the normal principal
coefficients vanish to order at least three, b_x,b_y to order two,
the mixed coefficient to order five, and h-1 to order one. Thus
mathscr R maps a homogeneous degree d to degrees at least d; after
a Laplacian right inverse it raises degree at least two.

## 2. A uniformly controlled homogeneous complement

Let P_d be the homogeneous polynomials of degree d in x,y, with the
coefficient l1 norm in z,w, extended by a weighted Fourier l1 norm
in theta if needed. Let Z_d be its subspace vanishing on both rays.
Write H_d=Im(z^d), C_d=Re(z^d) (these mean their polynomial extensions
in independent z,w). For F in P_(d-2), d>=2, define

  I_d(z^a w^e)=z^(a+1)w^(e+1)/[4(a+1)(e+1)],
  tau_d(F)=I_dF(v_2)-cos(d alpha)I_dF(v_1).              (C3)

Here v_1=(1,0), v_2=(c,zeta). One has
Delta I_dF=F, ||I_d||<=1/[4(d-1)], and
||tau_d||<=1/[2(d-1)]. Ray evaluation has norm at most one.

If d is NOT divisible by three, put Q_d=I (identity on P_(d-2)) and

  G_dF=I_dF-I_dF(v_1)C_d-tau_d(F)H_d/sin(d alpha).       (C4)

This is the unique member of Z_d with Delta G_dF=F, since
|sin(d alpha)|=zeta and the only harmonic polynomials are C_d,H_d.

If d is divisible by three (so d>=3), put sigma_d=cos(d alpha) and

  E_d=4(d-1)H_(d-2)/(sigma_d eta zeta),
  Q_dF=F-tau_d(F)E_d,
  G_dF=I_d Q_dF-I_d Q_dF(v_1)C_d.                       (C5)

Since I_dH_(d-2)=(x^2+y^2)H_(d-2)/[4(d-1)] and
sin((d-2)alpha)=sigma_d eta zeta, tau_d(E_d)=1.
Thus Q_d is a projection onto ker tau_d, precisely Delta(Z_d).
The compatibility condition is tau_d(F)=0. Formula (C5) has both
zero wall values, Delta G_d=Q_d, and zero H_d harmonic coefficient
in the pure-monomial convention. No actual zero kernel was inverted.

The explicit formulas give constants depending only on alpha:

  ||Q_d||<=1+2/zeta,
  ||G_d||<=C_alpha/(d-1) for every d>=2.                (C6)

For example C_alpha=2+2/zeta works for both cases. These estimates
are uniform in d and in every identical diagonal theta Fourier weight.
On Z_d, for d divisible by three define K_dP to be the H_d harmonic
coefficient, explicitly i times the difference of the pure z^d and
w^d coefficients. Then

  P=G_d Delta P+(K_dP)H_d;

for other d it is just P=G_d Delta P. The norm of K_d is at most one.
This constructs a complement for every increasing-size matrix in B13.
It is an algebraic complement, not an assumed spectral inverse.

## 3. Exact formal Schur equation and its three-degree leading row

Let G act degreewise by (G F)_d=G_d F_(d-2), and let Q act similarly
on the corresponding forcing degrees. Let H(a)=sum_(l in 3N) a_l H_l
for arbitrary smooth periodic coefficient functions a_l(theta).
The kernel equation is indexed by d in 3N and uses tau_d.
For formal series vanishing below a positive leading degree, G mathscr R
raises degree at least two. Therefore

  U(a)=(I+G mathscr R)^(-1)H(a)
       =sum_(j>=0)(-G mathscr R)^j H(a)                 (C7)

is an exact COEFFICIENTWISE finite expression at every degree.
The complete two-wall/PDE system is equivalent to

  W_tilde=U(a),
  S_d(a):=tau_d[(mathscr R U(a))_(d-2)]=0,
                                      for EVERY d in 3N. (C8)

Proof: a zero-wall solution decomposes degreewise as in section 2 and
satisfies W_tilde=H(a)-G mathscr R W_tilde. Conversely (C7) belongs
to the zero-wall ideal and has Laplacian -Q mathscr R U(a); its PDE
residual is (I-Q)mathscr R U(a), equal at each resonant degree to
E_d S_d(a). Hence it is zero if and only if (C8) holds. This proof
retains every radial and harmonic component and every kernel equation.

To identify the delayed diagonal exactly, expand Phi=Id+F_4+O(degree5),
where, for t_0=cx+zeta y,

  F_4=((c a_1 x^4-a_2 t_0^4)/zeta, a_1 x^4),
  D_4=F_4 dot grad_xy, J=k^2+L,
  mathscr R_2=J,
  mathscr R_3=2kappa x L-[Delta_xy,D_4].                (C9)

The subscript h means an operator taking degree d to degree d+h-2.
Indeed pullback by Id+F_4 changes Delta, to this order, to
Delta-[Delta,D_4]; the circular factor h adds 2kappa xL. The fifth
wall and mixed-theta terms have higher degree and cannot enter (C9).

Vary a_l alone, holding every lower kernel coefficient fixed. In (C7)
the degree-l variation is a_l H_l and the degree-(l+1) variation is
zero. Therefore the new term of S_(l+3) is exactly
tau_(l+3)(mathscr R_3(a_l H_l)). The first part of (C9) gives

  tau_(l+3)(2kappa x (L a_l)H_l)
    =kappa cos(l alpha)zeta l (L a_l)/[8(l+1)(l+2)].

For the commutator, Delta H_l=0 and
tau_d(Delta P)=P(v_2)-cos(d alpha)P(v_1) at resonant d;
the pure harmonic remainder has zero such difference. On each ray,
D_4H_l(v_i)=l cos(l arg(v_i))a_i, since its tangential derivative
vanishes there. Consequently the commutator contributes
-l cos(l alpha)D a_l. The exact delayed row is thus

  S_(l+3)(a)=K_l T_l a_l + a term depending only on earlier a_q,
  K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)],
  T_l=L-8(l+1)(l+2)D/(kappa zeta).                      (C10)

This independently recovers the three-degree kernel equation in the
flattened variables. The a_l parameters differ from the original
unflattened harmonic parameters by triangular terms from lower degrees;
the diagonal variation in (C10) is unchanged. No identification of their
full off-diagonal formulas is silently made.

## 4. A precise analytic-scale estimate, uniform in truncation

For a power series F=sum p_(a,e,ell) z^a w^e exp(iell theta), define

  ||F||_(rho,tau)=sum |p_(a,e,ell)|rho^(a+e)exp(tau|ell|).

Choose rho_0,tau_0>0 inside the common analytic domain of all coefficients
in (C2), and if necessary reduce them once so their displayed Fourier/
polynomial l1 norms are finite. Constants below depend on this choice
and the fixed geometry. For 0<rho'<rho<=rho_0 and
0<=tau'<tau<=tau_0, put h_r=rho-rho', h_t=tau-tau'. The coefficient
orders in section 1 and the elementary derivative estimates give

 ||mathscr R F||_(rho',tau')
 <=C[1+h_t^(-2)+rho'^3 h_r^(-2)+rho'^2 h_r^(-1)
                       +rho'^5/(h_t h_r)]||F||_(rho,tau). (C11)

For example d rho'^(d-1)<=rho^d/h_r and
d(d-1)rho'^(d-2)<=2rho^d/h_r^2 follow by summing geometric series;
|ell|^j exp(-h_t|ell|)<=j! h_t^(-j) for j=1,2 follows from the
exponential series. Multiplication is bounded because the norm is a
coefficient l1 algebra. The B^2 term of order ten and g'' term of
order five have not been dropped: their bounds are absorbed respectively
in rho'^3 h_r^(-2) and rho'^2 h_r^(-1) after rho_0<=1 is fixed.

If F vanishes in degrees below n>=3, mathscr R F starts in degree n,
so (C6) yields the concrete complete-block bound

 ||G mathscr R F||_(rho',tau')
 <=C rho'^2/(n+1)
   [1+h_t^(-2)+rho'^3 h_r^(-2)+rho'^2 h_r^(-1)
                       +rho'^5/(h_t h_r)]||F||_(rho,tau). (C12)

It holds for every finite polynomial truncation with the SAME constant,
and for convergent series by absolute summation. The prefactor 1/(n+1)
comes from the actual homogeneous complement, not from any T_l spectral
gap. It also explicitly displays all radius losses. It is a one-block
estimate, not a bound on the infinite inverse in (C7). Repeating it at
fixed positive radii would consume the h_r,h_t margins. Choosing successively
smaller margins makes its constants grow; no bounded Neumann series on
a single analytic space follows from (C12).

## 5. Exact resummation of the radial correlations lost by a raw norm

The constant subblock mathscr R_2=J can be solved on the entire kernel
data without any growth conjecture. For l in 3N and any A(theta), put

  E_0(AH_l)=sum_(h>=0) (-J)^h A
         (x^2+y^2)^h H_l/[4^h h!(l+1)_h],              (C13)

where (l+1)_0=1 and (l+1)_h=(l+1)...(l+h). Direct differentiation of
the radial polynomial gives
Delta[(x^2+y^2)^h H_l]=4h(l+h)(x^2+y^2)^(h-1)H_l.
Thus (Delta+J)E_0(AH_l)=0, and every summand has both wall traces zero.
Moreover (GJ)^h(AH_l) is exactly the unsigned expression in (C13):
at every stage its particular inverse already has both zero wall values
and no pure harmonic coefficient, so neither a wall correction nor the
cokernel projection changes it. This is an identity inside the actual
complement choice in sections 2--3.

For the Fourier coefficient A_ell exp(iell theta), let
J_ell=k^2+kappa^2/4-kappa^2ell^2. The absolute radial sum is bounded by

 sum_(h>=0) |J_ell|^h rho^(2h)/[4^h h!(l+1)_h]
 <= exp(rho sqrt(|J_ell|))
 <= exp((k+kappa/2)rho) exp(kappa rho |ell|).             (C14)

For the first inequality use (l+1)_h>=h! and
1/[4^h(h!)^2]<=1/(2h)!, since binom(2h,h)<=4^h. The second follows
from sqrt(|J_ell|)<=k+kappa/2+kappa|ell|. Therefore, if tau>=kappa rho,

 ||sum_(l in 3N) E_0(A_lH_l)||_(rho,tau-kappa rho)
 <= exp((k+kappa/2)rho)
                sum_(l in 3N) rho^l ||A_l||_(Fourier l1,tau). (C15)

This is an actual analytic synthesis estimate for the ENTIRE constant
subblock, uniform in every truncation and including arbitrary controlled
kernel data. For the normalized resonant input ell=mu(l), one also has
the sharper transverse growth estimate

 sum_(h>=0) |J_ell|^h rho^(2h)/[4^h h!(l+1)_h]
 <= exp(|J_ell|rho^2/[4(l+1)])<=exp(C(l+1)rho^2).         (C16)

In particular the repeatedly applied crude factor |J_ell|/(4(d-1))
misses the extra h! and rising-factorial denominator. The radial
correlations prevent the false factorial lower bound in this subblock.

## 6. Remaining analytic obligation

There is a rigorous stronger-domain estimate for the full constant
complement, which helps locate the remaining gap. If P_d belongs to
Z_d, then repeated application of (C6) gives

 ||G^h P_d|| <= C_alpha^h ||P_d||
                 /[2^h((d+1)/2)_h], h>=0.             (C16a)

Here G^h raises degree by2h, and ((d+1)/2)_h is the rising factorial.
For d>=1 this denominator is at least h!, so for fixed scalar lambda

 ||(I+lambda G)^(-1)F||_rho
  <=exp(C_alpha |lambda|rho^2/2)||F||_rho                (C16b)

for every analytic zero-wall F without a constant term. This is a
full correlated Neumann-series estimate at a FIXED transverse radius,
uniform in truncation; it is not an assertion about angular analyticity.
Define the stronger Gaussian Fourier norm

 ||F||_(rho,gamma;G)=sum |p_(a,e,ell)|rho^(a+e)exp(gamma ell^2).

For J_ell=k^2+kappa^2/4-kappa^2ell^2, (C16b) gives

 ||(I+GJ)^(-1)F||_(rho,gamma';G)
  <=exp[C_alpha(k^2+kappa^2/4)rho^2/2]||F||_(rho,gamma;G)

whenever gamma-gamma'>=C_alpha kappa^2rho^2/2 and gamma'>=0.
No ordinary analytic-strip norm is substituted for this Gaussian norm.
The actual variable-coefficient multiplication is not shown to preserve
a fixed such scale, and ordinary analytic input need not satisfy it.
The sharper harmonic-input estimate (C15), using only a linear Fourier
weight, remains the relevant distinction. Thus fixed-scalar convergence
does not settle the required theta-uniform analytic inverse.

Equations (C7)--(C10) are the precise full complement/kernel reduction.
Equation (C12) is a quantitative analytic-scale bound with n dependence,
and (C15) resums all repeated constant J terms without losing their
radial correlations. They go beyond merely naming the increasing matrix
L_0 in B13, but do not assert bounded invertibility of I+G mathscr R
or convergence of the full kernel equation.

Writing mathscr R=J+mathscr E gives the exact formal factorization

 (I+G mathscr R)^(-1)
  =[I+(I+GJ)^(-1)G mathscr E]^(-1)(I+GJ)^(-1).          (C17)

The action of (I+GJ)^(-1) on harmonic kernel data is paid by (C13)--(C15).
A comparable bounded estimate on the full range of G mathscr E, together
with the delayed equation (C10), remains unproved. In particular (C15)
alone is not a bound for the first factor in (C17). The variable transverse
principal coefficients, all angular terms, and every later periodic kernel
are still present there. No finite-dimensional scalar Fuchsian theorem
has been substituted for this operator-valued statement.

Subsequent author analysis in CONSTANT_COMPLEMENT_WORKING.md now refutes
the stronger arbitrary-data version of ordinary-analytic boundedness for
this particular constant complement: its sections1--5 derive and bound
an exact scalar recurrence, producing an analytic zero-wall input for
which (I+GJ)^(-1) is not jointly analytic at any positive radii. This is
still UNVERIFIED and is not part of the frozen submission. It does not
settle the actual reachable range coupled to (C10). It rules out using
an arbitrary-input inverse theorem as a shortcut for that coupled task.

The immediate next analytic target is that first factor and its Schur
kernel equation in a fixed pair of positive radii, with constants
controlled in the leading degree and independent of truncation. Neither
the scalar raw-row countertest nor the one-step upper bound refutes this
target; neither proves it. Actual fluid germs, a common angular relation
space, safe-fluid propagation and the original plane-wave consumer
remain separate later obligations. No actual physical counterpair is
constructed or assumed.
