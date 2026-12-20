# Every genuine ellipse satisfies the transverse trace condition

HM author proof for (L19). For a noncircular ellipse $D$, the entire family of normal derivatives of Dirichlet eigenfunctions from any finite list of eigenspaces is independent on each open boundary arc, when taken from bases. This statement includes repeated eigenvalues. It concerns the modes entering a long sleeve. The true scattered aperture response is still given by the full three-dimensional maps in guide-complex.md.

Take the foci on the $z$ axis, half-distance $c>0$, and put
$$
       z=c\cosh s\cos\theta,\qquad y=c\sinh s\sin\theta .
$$
In the collar of the ellipse $s=s_0>0$ the scale factor of both coordinates is $a=c\sqrt{\sinh^2s+\sin^2\theta}$. A Dirichlet solution for $\lambda>0$ satisfies there
$$
  \left[\partial_s^2+2q\cosh(2s)-L_q\right]\phi=0,\qquad
  L_q=-\partial_\theta^2+2q\cos(2\theta),\qquad q=\lambda c^2/4.
$$
The same formula holds throughout $0<s<s_0$. The pullback of the smooth interior solution through $s=0$ is smooth, with $\phi(-s,\theta)=\phi(s,-\theta)$.

Use the orthonormal spectral basis of the real periodic operator $L_q$ split by reflection $\theta\mapsto-\theta$ and shift by $\pi$. Existence follows from compactness of the periodic energy embedding after a positive shift of the bounded potential. For an angular eigenvalue $\mu$ the coefficient $R(s)$ satisfies
$$
 R''+(2q\cosh(2s)-\mu)R=0,\qquad R(s_0)=0.
$$
By reflection at zero it has either $R(0)=0$ or $R'(0)=0$. Thus integrating against $\bar R$ gives $R=0$ when $\mu>2q\cosh(2s_0)$. There are only finitely many remaining angular basis elements. Consequently $a(s_0,\theta)\partial_\nu\phi=\partial_s\phi$ at the boundary is a finite sum of analytic periodic eigenfunctions of $L_q$.

We show that such finite angular sums belonging to distinct $q>0$ are independent as groups. For an eigenfunction with eigenvalue $\mu$ the positive Fourier coefficients on an allowed parity chain satisfy, for $n$ large,
$$
       (n^2-\mu)A_n+q(A_{n-2}+A_{n+2})=0 .
$$
On the tail $m=n,n+2,\ldots$ the diagonal inverse has norm $O(n^{-2})$ and the off-diagonal operator has norm at most $2q$. Solving by the convergent inverse series with only the first entry of the load nonzero gives
$$
               A_n=-\frac{q}{n^2}(1+O(n^{-2}))A_{n-2}.
$$
The factor is nonzero for large $n$. If one such preceding entry vanished then the whole tail would vanish and backward recurrence, using $q>0$, would make the eigenfunction zero on that parity chain, including negative orders. Thus for each nonzero chain and $n\to\infty$ in the chain,
$$
                   |A_n|\asymp\frac{q^{n/2}}{(n!!)^2} .
$$
The two-sided estimate follows by multiplying the factors, since the absolute relative errors are summable. No assumption of simplicity of the angular eigenvalues is needed.

In a vanishing finite sum keep the largest $q$ with a nonzero group. Within it select one eigenvalue with nonzero component and apply the product of $L_q-\mu'$ over the other distinct eigenvalues of that group. Only a nonzero eigenfunction at the chosen $q$ remains from the top group. Each lower group's positive coefficients are bounded by a polynomial in $n$ times $q_{\rm lower}^{n/2}/(n!!)^2$ after this operation, since it uses finitely many shifts by 2 and polynomial weights. These cannot cancel the selected eigenfunction on a nonzero chain. This proves group independence.

Any putative normal-trace relation on an arc therefore extends around the ellipse by analyticity after multiplication by $a$, and splits into separate zero traces for each $\lambda$. Within one eigenspace the zero value and zero derivative force the entire combination to vanish by the radial ODE and interior continuation. This proves (L19) for every band. When $c=0$ the recurrence used here degenerates and radial eigenfunctions really can have proportional normal traces. The circular conclusion uses the independent angular proof of guide-length.md and rooms-oblique-long.md.
