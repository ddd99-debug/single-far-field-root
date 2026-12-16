# N406. Removing arbitrarily large finite Laurent terms in a signed comparison

Use the geometry and notation (1) of N404. Suppose its first estimate in (2) holds. Take the $\Delta$ and exact $s$ obtained there. Assume
\[
                          |\Delta|\ge \exp(-o(R)).                 \tag{1}
\]
For instance it suffices that $|\lambda-1|\ge\exp(-o(R))$. Fix a positive integer $L$. For arbitrary Laurent polynomials $P,Q$ with exponents from $-L$ to $L$ put
\[
 B=\max\big\{|P_0-Q_0|,\ |P_i|,\ |Q_i|:0<|i|\le L\big\},
\]
using subscripts for coefficients. On the given path
\[
                        \sup |P(v)-Q(u)|\ge e^{-o(R)} B .            \tag{2}
\]
The little-oh in the exponential can depend on the loss in (1), on $L$ and the fixed geometric constants, uniformly in the polynomials. This includes offset sizes tending to zero at any subexponential rate, as well as offsets of order $R$.

## Proof

Subtract a common constant, normalize $B=1$, and assume the supremum is at most $e^{-\delta R}$ on a sequence for a fixed $\delta>0$. Replace $u$ by $s(v)$ exactly as in N404 §1. All derivative costs of the normalized Laurent polynomials here and on fixed proportional enlargements are polynomial. Thus $P(v)-Q(s(v))$ is exponentially small on the projected continuum, and has at most polynomial upper cost on a union of proportional disks in the signed half-plane. By the loop argument of N404 §2 it is exponentially small on a disk of radius $cR$ centered at a point $v_0$ of that continuum. Every fixed-order derivative there has that smallness with exponent slack.

Let $w=s(v)-v$. At $v_0$ we have $\Re w=O(1)$, $|w|\le C R$ and $|w|\ge e^{-o(R)}$. Indeed (4) of N404 implies $|\Delta|\le(1+C/R)|w|$ by integrating the log derivative along the segment from $v$ to $s(v)$ in the signed half-plane. Also
\[
       w'=\frac{w}{v(1+\kappa s)},\qquad
           \chi=\lambda e^{-\kappa w},\quad
                  v=\frac{w}{\chi-1},\quad s=\frac{w\chi}{\chi-1}.
\]
Consequently any fixed number of derivatives in the local $w$ coordinate still has the exponential smallness at $w_0=w(v_0)$. This follows either by inversion of the finite Taylor jets, since $1/|w'|\le e^{o(R)}$, or by substitution of the displayed rational formulas.

Form the fixed-degree polynomial
\[
  A(w,\chi)=(\chi-1)^{3L}
        \left[(vs)^L(P(v)-Q(s))\right]_{v=w/(\chi-1),\,s=w\chi/(\chi-1)} .
\]
The powers in the bracket are nonnegative and the total degree is at most $3L$. Thus the coefficient map to $A$ is a fixed injective linear map after removal of a common constant: the rational substitution is inverted by $w=s-v,\ \chi=s/v$. Its coefficient norm has a fixed positive lower bound. But $A(w,\lambda e^{-\kappa w})$ is an exponential polynomial
\[
                    \sum_{j=0}^{3L} a_j(w)\lambda^j e^{-j\kappa w}
\]
with degrees $\le 3L$, whose derivatives of every fixed order at $w_0$ are exponentially small. The first $(3L+1)^2$ Taylor data, beginning at order zero, determine all the coefficients of $a_j(w_0+t)\lambda^j e^{-j\kappa w_0}$ by an invertible fixed matrix. Indeed the functions solve the monic equation $\prod_{j=0}^{3L}(\partial_t+j\kappa)^{3L+1}u=0$, and their polynomial-exponential blocks are independent by applying the factors of all but one block. Undoing translation costs a polynomial and $|\lambda e^{-\kappa w_0}|$ is bounded above and away from zero. Thus every coefficient of $A$ is exponentially small, a contradiction. This proves (2).

## Relative errors and reduction to the actual sine test

Suppose in the second equation of N404 (2) one has
\[
   C_a(v)=P(v)+C_a^0(v),\qquad \beta C_c(u)=Q(u)+\widetilde C_c^0(u)
\]
with the two remainders single-valued holomorphic on the fixed enlarged annuli there and bounded by $e^{\delta_0 R}$. Suppose the second error is now allowed to be
\[
                        e^{-\gamma R}(B+e^{\delta_0 R}) .            \tag{3}
\]
If $\delta_0>0$ is sufficiently small in terms of fixed N404 constants, the conclusion (3) of N404 still holds. Indeed the actual sine terms cost $e^{O(\sqrt R)}$. By (2), $e^{-o(R)} B\le C e^{\delta_0 R}+e^{-\gamma R}B$, so $B\le e^{\delta_0 R+o(R)}$. Remove the common constant from both sides. Both full cosine costs are now at most $e^{2\delta_0 R}$, including the polynomial factors. Apply N404 with $\gamma/2$ and choose $\delta_0$ below the required tolerance and $\gamma/4$; the enlarged annuli can be fixed at the start. The permissible integer $L$ can be arbitrarily large once fixed. The bound is not uniform in a degree growing with $R$.

The argument does not control a relative error multiplied by a larger, unobserved quantity at an intermediate low vertex. Nor does it replace the relative estimate by arbitrarily precise numerical fitting. It uses analytic identities of the original prescribed exponential against finite Laurent terms, followed by the actual sine extraction.
