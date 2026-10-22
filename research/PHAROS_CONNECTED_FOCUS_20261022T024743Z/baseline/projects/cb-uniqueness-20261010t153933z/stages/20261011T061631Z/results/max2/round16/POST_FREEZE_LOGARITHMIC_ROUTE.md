# Post-freeze logarithmic normal form: exact algebra and the unpaid analytic step

Author max2, round16. UNVERIFIED working continuation, outside the frozen
native request. This is a new route definition, not a convergence result.
It adds no physical seed, frequency, wall or parameter and invokes no
external theorem.

## 1. Full operator, including all three characters

Work with positive formal series h(theta,z), with periodic smooth
coefficients, for the exact scalar equation E h=f. Here

  E=I-C_beta-J,
  C_beta h=h(theta,beta(theta,z)),
  J h=[R(cpot S h)](theta,z,beta(theta,z)),

where S=sum_j(-R cpot)^j[h(x)-h(y)],
R F=(1/4) integral_y^x ds integral_0^y dt F(s,t), and

  cpot=Phi_+'(x)Phi_-'(y)
       [k^2+(1-kappa(Phi_+(x)+Phi_-(y))/2)^(-2)L],
  Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
  L=kappa^2(partial_theta^2+1/4).

The map beta is the exact second-wall graph formed by the inverse Phi
maps from the existing quartic/fifth-cosine walls. Its linear part is
omega z, omega=exp(-2i alpha), and omega^3=1, omega!=1.
No derivative is commuted past that evaluation.

Set M=I-E=C_beta+J and R0 h=h(theta,omega z).
The diagonal of M is R0 and M-R0 raises degree by at least2.
Therefore A=M^3-I strictly raises degree, and each coefficient in
the following formal logarithm/exponential is a finite sum:

  Llog=(1/3)log(M^3)
       =(1/3)sum_(j>=1)(-1)^(j+1)A^j/j,
  Dsemi=M exp(-Llog).                                    (L1)

These are linear operators, with their stated noncommutative products.
Llog commutes with M, since every term is a power of M^3-I.
The usual one-variable formal identity exp(log(1+t))=1+t,
applied coefficient by coefficient to A, gives

  Dsemi^3=I,   [Dsemi,Llog]=0,
  M=Dsemi exp(Llog).                                     (L2)

This separates the exact finite-order semisimple factor, rather than
discarding it by merely replacing E h=f with a threefold return.

Let Pi_c keep degrees c modulo3, c=0,1,2. Define

  Pihat_c=(1/3)sum_(j=0)^2 omega^(-cj)Dsemi^j,
  Wlog=sum_(c=0)^2 Pihat_c Pi_c.                          (L3)

Finite geometric sums and Dsemi^3=I show that the Pihat_c are
orthogonal algebraic projections, sum to I, and satisfy
Dsemi Pihat_c=omega^c Pihat_c. Their degree diagonal equals Pi_c,
so Wlog has identity diagonal and a formal triangular inverse.
The intertwining relation is

  Dsemi Wlog=Wlog R0.

Consequently

  Lbar=Wlog^(-1)Llog Wlog,  [Lbar,R0]=0,
  E=Wlog[I-R0 exp(Lbar)]Wlog^(-1).                        (L4)

All these identities hold at every finite cutoff. They require no
angular spectral inverse and make no boundedness claim.

## 2. Full forcing and reconstruction, exactly

For E h=f put a=Wlog^(-1)h and g=Wlog^(-1)f.
Because Lbar commutes with R0 it preserves each Pi_c subspace.
Write Lbar_c=Pi_c Lbar Pi_c. Define the formal scalar functions

  Psi(t)=(exp(t)-1)/t=1+t/2!+t^2/3!+...,
  B(t)=1/Psi(t), with B(0)=1,
  R_c(t)=(1-omega^c exp(t))^(-1), c=1,2.

Since each Lbar_c strictly raises degree, these substitutions are
finite coefficientwise. The constant denominators1-omega^c are
nonzero. The exact equivalent system is

  -Lbar_0 a_0=B(Lbar_0)Pi_0 g,
  a_c=R_c(Lbar_c)Pi_c g, c=1,2,
  h=Wlog(a_0+a_1+a_2).                                   (L5)

Indeed on Pi_0 the factor in(L4) is
1-exp(Lbar_0)=-Lbar_0 Psi(Lbar_0), and the factors commute.
On the other characters it is1-omega^c exp(Lbar_c).
Multiplication reverses all displayed operations and recovers E h=f.

In particular E h=0 iff h=Wlog a_0 with Lbar_0 a_0=0.
The two other characters of a vanish, but their actual h components
are retained by Wlog. For nonzero complete forcing both nonresonant
terms in(L5) are present. Neither a threefold necessary condition
alone nor an averaged trace can replace(L5).

## 3. Actual leading joint symbol and the existing canonical family

Put eta=cos(3alpha), zeta=sin(alpha), D=a2-eta a<0,
b=-8D/(kappa^3 zeta), and T_p=L+kappa^2 b(p+1)(p+2).
For p in3N write
gind_p=i eta kappa zeta p/[4(p+1)(p+2)].

The actual resonant gap-three coefficient of E is
-gind_p T_p. This follows internally from the wall contribution
2i eta D p and the integral contribution
-i eta kappa zeta p L/[4(p+1)(p+2)].
The constant-potential gap-two trace has the factor1-omega^p,
so it is zero on the resonant input. On every character the whole
degree-two operator changes character, hence its cyclic sum in
M^3 vanishes:
the multiplier is a multiple of1+omega^2+omega^4=0.
Thus M^3-I and Llog have no degree-two coefficient.

On a resonant input, the gap-three term of M^3 is therefore exactly
3gind_p T_p, and the one of Llog is gind_p T_p.
The degree-two term of Wlog vanishes on the resonant input, since
the degree-two term of Dsemi=M exp(-Llog) there is the degree-two
term of M, which was zero. No conjugation correction can alter the
gap-three term of Lbar_0. Consequently

  gind(D_z)^(-1)z^(-3)Lbar_0
      =T(D_z,L)-Blog,                                   (L6)

where D_z=z partial_z, T(D_z,L)=L+kappa^2 b(D_z+1)(D_z+2),
and Blog is strictly triangular on positive multiples of3.

The frequency grading is also retained. One g=epsilon cos(r theta)
factor always costs at least4 transverse degrees in the exact wall
map. Integration and angular differentiation add no frequency.
All products, logarithms, exponentials, projections and triangular
inverses in(L1)--(L6) preserve this grading. Hence Wlog and its
inverse shift frequency by at most r floor(gap/4), and
Blog_(p+3h,p) shifts by at most hr because
floor((3h+3)/4)<=h for h>=1.

Now use ONLY the accepted strict-cone hypothesis of
factc3b12ad171482057: existing n and admissible q>=n, either sign
sigma, and mu'(x)>=r/3+delta>r/3.
At d_j=q+3j every actual inverse T_(d_j)^(-1) on the inherited
cone |ell-sigma mu(q)|<=rj has the accepted j-dependent gap.
No T_q inverse is taken. The transformations above shift frequencies
too little to create either later true periodic kernel from a lower
origin, while their identity diagonal preserves each leading origin.
Thus they preserve the full formal family and its existing canonical
zero-later-kernel convention.

With Klog_(j,i)=T_(q+3j)^(-1)Blog_(q+3j,q+3i), the actual complete
plus-axis column can therefore be written formally as

  h^(q,sigma)=Wlog(I-Klog)^(-1)e_(q,sigma),               (L7)

where e_(q,sigma) has only coefficient
e^(i sigma mu(q)theta)/(2i) at degree q.
This is an alternative exact expression for the same unpaid column,
not a new seed family or an analytic estimate.

## 4. Why a logarithm might expose useful cancellation

There is a precise elementary reason to test this route. For the
EXISTING analytic beta, its third iterate phi=beta o beta o beta
is tangent to the identity. Its composition operator C_phi is an
algebra automorphism of formal functions in(theta,z), fixing all
functions of theta alone. The formal logarithm log C_phi is a
derivation in z.

Here is a proof, so no embedding theorem is assumed. At each finite
transverse cutoff, define C_phi^t by the finite binomial expansion
sum_j binom(t,j)(C_phi-I)^j. For nonnegative integer t this is
iterated composition and preserves products. At a fixed coefficient
the product-preservation identity is polynomial in t, so validity for
all nonnegative integers proves it for every t. Differentiating at
t=0 gives the Leibniz identity for log C_phi. It kills the coefficient
functions of theta. Applied to monomials, the Leibniz identity gives

  (log C_phi)(v(theta)z^p)
       =p v(theta)z^(p-1)(log C_phi)z.

By formal continuity this identifies log C_phi with v0(theta,z)partial_z,
where v0=(log C_phi)z. At every fixed degree gap its p dependence is
therefore exactly linear, even though C_phi has binomial powers of p
of unbounded degree. The logarithm cancels those powers coefficientwise.

This argument does NOT apply to the full M=C_beta+J: M is not an
algebra automorphism. Its actual multiplicativity defect is

  M(fg)-(Mf)(Mg)
    =J(fg)-(C_beta f)Jg-(C_beta g)Jf-(Jf)(Jg).             (L8)

Every J term contains the full potential, angular derivatives and
first-wall reconstruction. Equation(L8) states exactly what must be
controlled before treating the actual Llog as a finite-order or
bounded-symbol generator. Setting this defect to zero would change
the operator. Nor does a formal vector-field logarithm automatically
converge analytically.

## 5. Screened plan and next unpaid claim

The finite algebra(L1)--(L7) is complete as a formal reduction.
The proposal is to estimate the actual logarithmic generator and
its full Wlog reconstruction on the accepted cones, retaining(L8).
It would have to produce a cutoff-independent bound for

  Wlog(I-Klog)^(-1)e_(q,sigma)

with the same weighted origin norm as the frozen canonical criterion.
For arbitrary source estimates, B(Lbar_0), both R_c(Lbar_c), and
Wlog^(-1)f in(L5) must also be controlled.

No bound for any of those formal operator functions is claimed.
Scalar Fuchsian theory still cannot be invoked merely from(L6);
the logarithmic off-diagonal entries and their angular order remain
uncontrolled. The calculation gives a route to all-order signed
cancellation with an exact forcing audit, not a solution of it.

The separately derived constant-potential preconditioner could be
inserted before this construction to remove its degree-two branch.
That possible combination is a future plan: both manuscripts remain
unverified, and no composite analytic theorem is asserted.

