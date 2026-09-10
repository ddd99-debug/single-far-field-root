# The exact Mellin/angular interface and a common-carrier obstruction

STATUS: NEW AUTHOR CANDIDATE, NOT FRESH VERIFIED. This is a bounded independent
mathematical attack. It does not decide the actual signed source, QTAIL, or
the original single-plane physical obstacle problem. No verifier verdict is
a premise. Sources and their actual read scope are bound separately.

## T1. Complete angular conversion and radial operator

Put S_l(w)=i^(-l)P_l(iw), L_l=(2l-1)!!/l!, with L_0=1. For a sequence
|Z_l|<=C K^l/l! and any fixed integer d>=0, the complete entire transform is

 [w^n] sum_l Z_l S_l^(d)(w)
   = (n+d)!/n! L_(n+d)
       sum_(s>=0) (n+d+1/2)_s Z_(n+d+2s)/s!.              (A)

Every sum and differentiation in (A) is justified locally uniformly.
Low Taylor coefficients include all higher angular degrees.

Let q_l, l>=1, satisfy |q_l|<=M rho^(l+1), 0<rho<=1, and define Q S_l'=q_l S_l'.
For f(w)=sum f_n w^n with |f_n|<=C T^n/n!, its complete Taylor action is

 [w^n]Qf=sum_(j>=0) (n+2j)!/n! f_(n+2j)
               q[lambda_(n+1),...,lambda_(n+2j+1)],       (B)
 lambda_l=l(l+1).

The divided differences use only the discrete q_l. The sum is absolute and
defines the locally uniform polynomial extension, with

 |Qf(w)|<=CM rho^2 exp(T^2/5) exp(rho T |w|).             (C)

This recovers the exact interface in the supplied SIGNED_TRANSFORM_PROOF
by a proof included here; it is not a new claim of novelty for (A)--(C).

## T2. What an entire Mellin germ does imply for the radial operator

Define P_t S_l'=t^(l+1)S_l', 0<t<=1. Suppose

 q_l=alpha^(l+1) r_l, 0<alpha<1,
 r_l=c+integral_0^T exp(-ls)k(s)ds+epsilon_l,T,
 |epsilon_l,T|<=C_T exp(-Tl),                            (D)

for every fixed admissible T>0. Finite initial entries are absorbed into
the exact epsilon, never deleted. Then on every f as in T1,

 Qf=c P_alpha f
       +integral_0^T exp(s)k(s) P_(alpha exp(-s))f ds
       +R_T f,                                         (E)

where R_T is the exact spectral multiplier alpha^(l+1)epsilon_l,T and
type(R_T f)<=alpha exp(-T) type(f). The integral is an entire-function
integral with all convergence justified. P_t P_u=P_(tu).

On polynomials N=Sqrt(L+1/4)-1/2, with L=(1+w^2)D^2+4wD+2 and the square
root defined by its positive discrete eigenvalues, has N S_l'=l S_l'.
Thus P_t=t exp((log t)N), not ordinary Taylor dilation. Exactly,

 P_t(w^2)=t^4 w^2+(t^4-t^2)/5.                         (F)

A normalized zero entire Mellin germ yields a radial operator of
exponential type zero on finite-type inputs. This does not assert an
order bound below one, does not set that operator to zero, and does not
apply after multiplying its output by a positive-type field.

## T3. Exact obstruction to an automatic common carrier

For any gamma>0 and 0<p<1/2 choose an integer d>=3 with 1/d<=p. Set

 Phi_d(z)=sum_(m>=0) z^m/(m!)^d,
 H_1(z)=exp(gamma z), H_2(z)=exp(gamma z)Phi_d(z).          (G)

Both independently satisfy the endpoint theorem's entire-carrier growth
hypothesis, and their individual complete scalar Mellin symbols are
identically 1 (constant 1, entire kernel zero, remainder zero).

Nevertheless there is NO common entire F of exponential type at most gamma
and NO two symbols a,b in any common local polynomial/Laplace class A_R,
R>0 as defined in the supplied kernel proof, such that, eventually in n,

 [z^n]H_1=a_n [z^n]F,  [z^n]H_2=b_n [z^n]F.             (H)

In particular this is impossible for the bounded class M_R, hence for
M_ent, and for every F=exp(gamma z)G with the endpoint growth bound.
The obstruction persists after arbitrary finite coefficient alterations
and on the even subsequence alone. Thus evenized block representations
cannot evade it by discarding finitely many initial terms.

This refutes only the inference from independent scalar kernels to a
simultaneous common carrier. It is NOT a counterexample to the endpoint
theorem or a proof that the actual whole signed sum has no representation.
Indeed H_1+H_2 and H_1-H_2 in this example themselves have valid identity
symbols and carriers exp(gamma z)(1+Phi_d) and exp(gamma z)(1-Phi_d).

## Actual interface still to prove

Conditional on the supplied complete Bessel-symbol representation, (E)
applies to the actual Q_l=y_l(b)/y_l(a). It does not convert that operator
into a coefficient multiplier of the same F as any other radiation block.
The actual C_b-Q C_a retains products, derivatives, parity, every angular
shell, the entire radial sum and exact exponentially flat terms.
Using the supplied type(C_a)<=b^2/a, the explicit fixed-cutoff radial
remainder satisfies type(R_T C_a)<=b exp(-T)<b. This is a conditional
strictly smaller-type remainder, not a lower bound for the retained part.

A sufficient next statement is a complete equality of that entire source
to the evenization of a finite signed family M_(a_j)F, with one actual
F=exp(b z)G, G satisfying a growth bound with p<1/2, each a_j satisfying
the root endpoint formula, and the combined constant or analytic germ
proved nonzero. All finite coefficients or any separate residual must be
accounted for explicitly. Neither scalar closure nor this audit supplies
that equality. T3 shows why a common carrier cannot be granted abstractly.
