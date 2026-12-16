# NWD47-2. Recovering the sign by a cubic primitive

Let $f=f_n$ be a sequence of smooth real inputs with the bounds (3) of NWD47-1 for $f$ and $f^2$ in place of $f_2$. Put $g=\mathcal S f$, $\Delta=\mathcal S(f^2)-g^2$. Suppose on each fixed compact interval
\[
  \Delta=2gB+C,\quad
 \|B\|_\infty+\|C\|_\infty+\int(1+|g|^2)(|dB|+|dC|)\longrightarrow0,       \tag{1}
\]
where $B,C$ are continuous of bounded variation. Then $f,g$ are relatively compact in $L^P_{\rm loc}$, $P=256$. Neither a local modulus on an inverse nor a uniform sup bound on $f,g$ is needed. The local $L^P$ bound for $g$ follows at once from the Hilbert kernel and the exponential tail of $\mathcal S$. All calculations can use smooth inputs and their smooth transforms as supplied by NWD47-1. The individual continuous $B,C$ are differentiated only as measures.

## 1. Two disk estimates

Work on a periodic circle with standard positive modes $e^{im\theta}$, $m\ge0$. Let $P_-$ denote projection to strictly negative modes. If $a,b$ are analytic functions in the disk with smooth boundary values, denote by $I(a,b)$ the analytic primitive of $a\,db$ vanishing at zero. Then
\[
                       \|I(a,b)\|_2\le C\|a\|_4\|b\|_4.             \tag{2}
\]
All norms here are on the circle with normalized measure. For proof write $d\lambda=\log(1/|z|)\,dA(z)$ on the disk, where $dA$ is ordinary area. Integration of the radial means gives
$\int \Delta_{\rm eucl} F\,d\lambda=2\pi(\mathrm{avg}_{\partial}F-F(0))$.
Thus the square of the left side of (2) equals a fixed multiple of $\int |a|^2|b'|^2d\lambda$. Expand
\[
 \Delta_{\rm eucl}(|a|^2|b|^2)=
    4|a|^2|b'|^2+4|b|^2|a'|^2+2\nabla |a|^2\cdot\nabla |b|^2.
\]
The integral on the left is at most $2\pi\|a\|_4^2\|b\|_4^2$. The absolute integral of the last term has the same type of bound by Cauchy–Schwarz and
$|\nabla |a|^2|^2=4|a|^2|a'|^2=\Delta_{\rm eucl}|a|^4/4$, likewise for $b$. This proves (2). Also, for a fixed polynomial $b$, $a\mapsto I(a,b)$ takes bounded $L^4$ sets into a relatively compact set in $L^2$, by the boundary derivative bound or directly from Fourier coefficients. By polynomial approximation and (2) the same compactness holds when $b$ ranges over a relatively compact analytic family in $L^4$.

For any smooth $c$ on the circle and analytic $a$ as above,
\[
                 \| (P_-(ca))'\|_{4/3}\le C\|c'\|_2\|a\|_4 .        \tag{3}
\]
Primes on boundary functions here denote angular derivative. Against a smooth test use the bilinear pairing without conjugation, project the test to positive modes giving $b$, and integrate by parts. The resulting integral is $-\int c\,a\, b'=\int c' I(a,b)$. Apply (2) and boundedness of the circle Hilbert projection on $L^4$. This establishes (3), with no derivative of $a$ on the right.

## 2. The almost analytic functions

Take a real smooth cutoff $\chi$ supported in a fixed bounded interval and one on the smaller interval of interest. Put on a sufficiently large circle, after linear rescaling if needed,
\[
 F=\chi f,\quad G=\chi g,\quad D=\chi^2\Delta,\qquad
 z=F-iG,\quad w=F^2-i(G^2+D).
\]
The derivatives of $P_-z$ in $L^P$ and of $P_-w$ in $L^{P/2}$ are uniformly bounded, as are their undifferentiated norms in the corresponding exponents. To check the claim, on a buffered window $\mathcal S$ equals minus the Hilbert transform of a larger localization plus a remainder bounded into $W^{1,q}$ for $q=P$ on $f$ and $q=P/2$ on $f^2$. The uncentered kernel in log time has at zero its simple principal pole plus an analytic coefficient times $\log|v|$ and a regular term (NEN45-3 §1, NVC46-2). After removal of the pole the first derivative thus has only a simple Hilbert pole and integrable local terms. Tails and their derivatives are summable by (3) of NWD47-1. The change from local to circle Hilbert kernels and the smooth cutoff commutator have smooth kernels on the needed buffers. On strictly negative modes $H=i$, so the principal parts of $F-iG$ and $F^2-i\chi^2\mathcal S(f^2)$ have zero negative projections. These observations give the asserted bounds.

Set
\[
 Z=(1-i)z,\qquad u=F-G,\qquad
 W=(1+i)w-i z^2 = u^2+(1-i)D.                                      \tag{4}
\]
Here $\Re Z=u$, $\Im Z=-(F+G)$. The equality in (4) is exact. The negative part of $W$ is bounded in $W^{1,4/3}$ by (3): split $z=z_++z_-$ with $z_-=P_-z$, use the product rule on $z_-^2$, (3) on $z_+z_-$ and positivity of the modes of $z_+^2$. The derivative bound also gives uniform compactness of $P_-W$ on the circle, by integration and Hölder's inequality. Since $D\to0$ in $L^P$ by (1), the real function $u^2$ has relatively compact negative part in $L^{P/2}$. Conjugation and the bounded mean then give
\[
                   u^2,\ W\quad\text{relatively compact in }L^{P/2}. \tag{5}
\]
It would be unjustified to take a signed square root of this assertion in $L^P$ without further information.

## 3. Primitive compactness

The angular primitives of $Z W'$ are relatively compact in $L^1$ modulo additive constants on any fixed subinterval. To see this, decompose both into nonnegative and negative modes. The all-nonnegative part is a primitive of $Z_+ W_+'$, so is compact modulo constants in $L^2$ by (2), (5) and the $L^4$ projection bound. Every product containing $W_-'$ is uniformly in $L^q$ for some $q>1$ by (3) and $Z\in L^P$. Its primitives are compact. For $Z_- W_+'$ use integration by parts: $Z_- W_+$ is relatively compact in $L^1$ since $Z_-$ is bounded in $W^{1,P}$ and $W_+$ is compact in $L^4$. The primitives of $Z_-' W_+$ are again compact by the positive integrability margin. These decompositions allow subtraction of the mean of each primitive on the interval, so no point evaluations of bounded $L^p$ families are needed.

The real part of this same derivative is
\[
    \Re(ZW')=\tfrac{2}{3}(u^3)' -2G D'.                             \tag{6}
\]
Indeed the coefficient of $D'$ is $\Re((1-i)Z)=u-(F+G)=-2G$. This exact factor is important, as only the $g$ weight occurs in (1). On the interval where $\chi=1$, (1) gives the distributional identity
\[
         g\,\Delta'=(g^2 B)' + g^2 B' + g C'.                        \tag{7}
\]
The first term has a primitive tending to zero in $L^1$ by the local norm of $g$ and $\|B\|_\infty\to0$. The other two terms have total variation tending to zero by (1). Therefore (6) gives compactness of $u^3$ modulo constants in $L^1$ on this smaller interval. Its means are bounded by the local $L^P$ estimates. Passing to subsequences and taking the real cube root gives convergence in measure of $u$. By (5) the family $|u|^P$ is uniformly integrable, hence convergence holds strongly in $L^P$ there. Using a larger cutoff first and then restricting permits every compact interval.

Finally $\Re Z=u$ recovers the imaginary part of $Z$ modulo its mean and the already compact $P_-Z$ via the Hilbert transform. For clarity, the previous argument gives local strong compactness of $f-g$ on the whole support of any new cutoff by first taking one equal to one there. For that new cutoff $\Re Z$ is thus compact on the circle, and the real part of $Z-P_-Z$ determines its positive modes by twice the positive projection, with the bounded imaginary constant handled separately. Boundedness on $L^P$ gives compactness of $Z$, hence of $F,G$. A diagonal choice establishes the assertion.

The compactness proof uses the actual two quadratures only through the variation law of NWD47-1. Smallness of the square defect by itself does not establish the control in (7), nor does a count of real preimages.
