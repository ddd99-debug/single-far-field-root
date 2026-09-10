# Root candidate: continuity of the exact diagonal multiplier

Status: new author derivation, NOT_FRESH_VERIFIED. This only justifies an
operator reformulation; it gives no nonlinear lower bound and no QTAIL verdict.
It is independent of any prior scoped PASS. The native signed-transform
lane separately recorded its own triangular formula at13:51:16.747424UTC.

Put S_l(w)=i^(-l)P_l(iw), l>=1, and lambda_l=l(l+1).
The polynomials S_l' satisfy
L S_l'=lambda_l S_l', where L=(1+w^2)d^2+4w d+2.
For any bounded real or complex sequence q_l, define the polynomial operator
T_q S_l'=q_l S_l'. Let M=sup_l |q_l|.

For n>=0 the exact finite-dimensional triangular functional-calculus formula is

    T_q w^n = sum_(j=0)^floor(n/2)
       n!/(n-2j)! q[lambda_(n+1),lambda_(n-1),...,lambda_(n-2j+1)]
                       w^(n-2j).

Here divided differences mean the unique polynomial interpolating the finite
node values q_l, not an assumed analytic interpolation of the entire sequence.
To prove the formula, restrict L to monomials w^n,w^(n-2),... . Its diagonal
entries are the distinct displayed lambda values and its only adjacent
off-diagonal entries are m(m-1). Applying an interpolating polynomial to
this bidiagonal matrix gives the path product n!/(n-2j)! times the node
divided difference. The matrix identity follows first for monomials in L
by induction, equivalently the recursive divided-difference identity, and
then by linearity for the interpolating polynomial. Its eigenvectors are
the corresponding S_l', so this is exactly T_q on this polynomial space.

Within one parity, consecutive nodes have separation
lambda_(l+2)-lambda_l=4l+6>=10. In j+1 such nodes the Lagrange formula gives

    |q[x_0,...,x_j]|
       <= M sum_(h=0)^j 1/(10^j h!(j-h)!)
        = M/(5^j j!).

Therefore, if f(w)=sum_n a_n w^n with |a_n|<=C sigma^n/n!, sigma>0,
then the complete double series defining T_q f is absolutely convergent
and satisfies for every complex w

    sum_(n,j) |a_n| n!/(n-2j)! |q[nodes]| |w|^(n-2j)
       <= CM exp(sigma |w|+sigma^2/5).

Reindex n=h+2j and sum the two ordinary exponential series to obtain the
bound. The Weierstrass theorem gives an entire result and termwise
operations on compact sets. Any entire function of finite exponential type
has such a coefficient bound after choosing sigma strictly larger than its
type: Cauchy's estimate optimized at radius n/tau gives a factor O(sqrt n)
times tau^n/n!, absorbed by sigma^n/n! when type<tau<sigma.

This proves a continuous polynomial extension of the multiplier on each
such coefficient class; it does NOT by itself identify the extension with
a different infinite spectral prescription. That identification requires
showing the actual Legendre partial sums converge in a suitable coefficient
class, or directly proving the justified interchange of their exact
coefficient expansions. The actual factorial Legendre estimates should
make this check possible, but it is not silently assumed here.

For the actual Q_l=y_l(b)/y_l(a), boundedness additionally needs every
low-degree denominator defined; M96R explicitly identified this prerequisite
as missing in its submitted proof, and M97 is adding its elementary
nonvanishing proof. Even once that is repaired, the estimate above has
type bound sigma, not alpha sigma. Thus it neither computes the exact
radial type contraction nor excludes cancellation in the complete actual
two-wall mismatch. Those are the important remaining steps.

## Subsequent completion of the spectral identification

The preceding open identification can be checked for the actual factorial
Legendre class as follows. Define the Taylor norm
||f||_sigma=sum_n |a_n| n!/sigma^n. The polynomial coefficient formula gives

    ||S_l'||_sigma <= (2l-1)!! sigma^(-(l-1)) exp(sigma^2/2).

Indeed, relative to its leading-degree contribution, the term of degree
l-2s-1 contributes

    sigma^(2s)/s! * l!/(l-s)! * (2l-2s)!/(2l)!
       = sigma^(2s)/s! product_(v=0)^(s-1) 1/[2(2l-2v-1)]
       <= (sigma^2/2)^s/s!.

The allowed indices have l-2s-1>=0; no negative-degree derivative term is
included. Summing proves the bound. Since (2l-1)!! <= 2^l l!, actual
coefficients |g_l|<=C K^l/l! yield convergence of sum_l g_l S_l' in this
norm whenever sigma>2K. The same holds for sum_l q_l g_l S_l' since q is
bounded. The previous absolute Taylor bound, applied to any input with
Taylor norm eta, yields output bounded by eta M exp(sigma |w|+sigma^2/5).
It therefore sends convergence in the Taylor norm to uniform convergence
on compact sets. Applying it to these Legendre partial sums proves that
its entire extension equals the original spectral multiplier on the actual
factorial Legendre class. This resolves the earlier identification question
within exactly that class. It still proves no sharp type contraction or
nonlinear cancellation lower bound. All of this remains an unverified
root candidate, pending inclusion in a complete fresh-checked proof if used.