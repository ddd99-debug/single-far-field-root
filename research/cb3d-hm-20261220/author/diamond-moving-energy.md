# A logarithmic angular energy estimate with one corner in the weight

Use diamond-moving.md §§1–3. Here all norms without weights are
on $y_0\le y<\infty$ and the doubled angular circle in $\theta$.
We retain the notation $Y=\sqrt n$, $M=\min(y,Y)$,
$\psi=ny-A n\log M$, $w=M^{-8}e^{2i\theta}$, and $D,L$ are taken
before restriction to this contour. We prove the needed lower
bound at the two first-order factors.

## 1. The restricted first-order operators

On the contour the pulled-back derivatives are
$$
 L=-i\partial_\theta/2,\qquad
 D=-\partial_y-8(M'/M)L .
$$
Thus after conjugating by $e^\psi$ and dividing by the invertible
coefficient $\delta\mp\sigma$ the operators $T_\pm$ have the form
$$
 H=\partial_y+a L-\psi'+b,\qquad
 a=(\delta\mp\sigma)^{-1}+8M'/M,\qquad
 b=-t_0+(\gamma\pm1/2)/(\delta\mp\sigma).                     \tag{H1}
$$
Only here $b$ denotes a bounded coefficient. On either open piece
the coefficients satisfy
$$
 \begin{split}
 a&=\delta^{-1}+8M'/M+O(M^{-4}),\\
 b&=-t_0+(\gamma\pm1/2)/\delta+O(M^{-4}).
 \end{split}
$$
The error bounds hold after any fixed number of angular derivatives.
On $y<Y$ their $y$ derivatives are $O(y^{-5})$ and on $y>Y$
the coefficients are constant in $y$. This follows directly
from $\sigma=O(\sqrt w)$ analytic on the double cover.
The real part of $a$ is bounded below by a positive constant
for large $n$.

We work with continuous, piecewise smooth functions $f$ vanishing
at $y_0$, with their needed angular derivatives continuous as well
and sufficient decay for all integrations by parts. They can have
one-sided $y$ derivatives at $Y$. For the two applications below
flatness ensures the decay for each fixed $n$.

## 2. Symmetric and antisymmetric parts

For fixed $y$, decompose $aL-\psi'+b=S+K$ into its symmetric
and skew-symmetric parts on the circle. In particular
$$
 S=\tfrac12(a_R L+L a_R)-\psi'+b_R+O(M^{-4}),\qquad
 K=\tfrac i2(a_I L+L a_I)+i b_I+O(M^{-4}),
$$
where subscripts denote real and imaginary parts. The last terms
are multiplication by combinations of the angular derivatives
of $a$, with the same derivative estimates as its errors.
Using the real part of the complex pairing and integrating on
each open piece gives the identity
$$
 \begin{split}
 \|H f\|_2^2={}&
 \|\partial_y f+Kf\|_2^2+\|S f\|_2^2\\
 &+\int\langle([S,K]-S_y)f,f\rangle_\theta\,dy\\
 &+\langle (S(Y-)-S(Y+)) f(Y),f(Y)\rangle_\theta .
 \end{split}                                                    \tag{H2}
$$
The integral excludes the corner. The endpoint difference is
computed separately, with the sign given by integrating
$2\Re\langle Sf,\partial_y f\rangle$ on both pieces.
Since both scalar first-order leading coefficients commute,
the differential expression $[S,K]$ has order at most one.
Its coefficients are $O(M^{-4})$ by (H1), since the
large scalar $\psi'$ commutes with the angular operators and
all imaginary and angularly differentiated coefficients have
this smallness. In particular the commutator does not contain
$O(M^{-4})L^2$.

For $y<Y$ we have
$$
 [S,K]-S_y=\frac8{y^2}L+\frac{A n}{y^2}
                           +O(y^{-4})L+O(y^{-4}).
$$
To estimate the form, write $S=a_R L-\psi'+b_*$ with $b_*$
bounded. Thus $Lf=a_R^{-1}(Sf+\psi'f-b_* f)$. Since
$\psi'=n(1-A/y)>0$ for large $n$, the leading $L$ term in
the form contributes at least
$-C y^{-2}(\|Sf\|_\theta\|f\|_\theta+\|f\|_\theta^2)$.
The error costs at most
$C y^{-4}(\|Sf\|_\theta\|f\|_\theta+n\|f\|_\theta^2)$.
By the elementary product inequality, adding $\|S f\|_\theta^2$
gives the lower bound $c n y^{-2}\|f\|_\theta^2$ on this piece.

For $y>Y$, compare $S$ with the real angular multiplier
$$
 S_{\rm tail}=\delta^{-1}L-n-t_0+(\gamma\pm1/2)/\delta.
$$
Condition (M2) gives $\|S_{\rm tail} f\|_\theta\ge c\|f\|_\theta$
because $L$ takes values in $\tfrac12\mathbb Z$. The comparison
error is bounded by
$$
 C Y^{-4}(\|S_{\rm tail} f\|_\theta+n\|f\|_\theta).
$$
As $nY^{-4}\to0$, $S$ has a fixed positive lower bound in norm
on this piece as well. The commutator form costs at most
$C Y^{-4}(\|Sf\|_\theta\|f\|_\theta+n\|f\|_\theta^2)$, which
can be absorbed. Thus the bulk of (H2) on both pieces is at least
$$
                       c\|\sqrt n\,M^{-1} f\|_2^2 .          \tag{H3}
$$

## 3. The angular tail at the corner

At $Y$, the only jumps in $S$ are from $8M'/M$ and $\psi'$.
Hence
$$
       S(Y-)-S(Y+)=(8L+A n)/Y .
$$
Its negative subspace is supported on angular modes
$L=j<-A n/8$. For the applications
$$
 f_1=e^\psi M^{-1} U,\qquad f_2=e^\psi T_- U
$$
these modes give an absolutely negligible cost. Indeed $U=BX$
uses the holomorphic inputs of (M1) and the radial cutoff is
constant near $Y$. The same annular holomorphy holds for $T_-U$
on the double cover.
On $|w|=e^{-c_1 Y}$ the unweighted functions are uniformly
bounded, using Cauchy estimates on the larger annulus for
$w\partial_w$ and fixed logarithmic derivative. For $j<0$
Cauchy's integral formula on the inner circle gives for either
weighted trace at $Y$ an upper bound
$$
        C e^{nY}
             \left(e^{-c_1Y}Y^8\right)^{|j|}.
$$
The coefficient is relative to the basis $e^{2ij\theta}$ for
$j\in\tfrac12\mathbb Z$; equivalently take the Laurent expansion
in $\sqrt w$. Choosing $A>100/c_1$, the total negative contribution
to the form is $\le C e^{-nY}$ in modulus for large $n$ after
summing with the factor $(8|j|+A n)/Y$.
Both test functions are continuous at $Y$. In particular $T_-U$
is the restriction of the original differential expression,
whose single value at fixed $(y,w)$ is independent of the two
slopes of the contour. This explains why the derivative of the
moving contour in (H1) causes no additional boundary prescription.

## 4. Composition

Since $|\delta\mp\sigma|$ is bounded away from zero and infinity,
(H2)–(H3) and the corner estimate first give
$$
       \|e^\psi T_+T_- U\|_2
          \ge c\sqrt n\,\|e^\psi M^{-1}T_- U\|_2-Ce^{-nY/2}.
$$
For the other factor apply the first-order inequality to
$f_1=e^\psi M^{-1} U$. The commutator with $M^{-1}$ is a bounded
multiple of $M^{-2}$ on each piece, with no delta measure since
$M^{-1}$ is continuous. We obtain
$$
 \|e^\psi M^{-1}T_- U\|_2
       \ge (c\sqrt n-C)\|e^\psi M^{-2} U\|_2-Ce^{-nY/2}.
$$
The two estimates yield the required inequality in
diamond-moving.md. Only the composition is asserted and used
for these analytic inputs. Arbitrary negative-frequency data at
the corner would not enjoy this proof.
