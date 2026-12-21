# Exploratory comparison only: a two-arm transform in the planar quadrant

## LQ1. The deliberately truncated problem

This file records an inverse calculation and why it **does not** solve the positive-$T$ problem for the actual pair of LT. It is independent of the proof of LT and of every construction in U, Y and ZC.

Take the flat two-dimensional Laplace quadrant, replace momentarily the actual input pressures by
$$
                      P(s)=c s+d s^3,\qquad s>0
$$
with $c,d$ two independent fixed real vectors in $\mathbb R^2$. For two scalar height variations $f(s),g(s)$ on the positive and the negative arms consider the vector
$$
 \begin{split}
 {\cal D}(x)={}&\frac{2}{\pi}\operatorname{fp}\int_0^\infty
       ((s-x)^{-2}-(s+x)^{-2})P(s)f(s)\,ds\\
   &+\frac{1}{\pi}\int_0^\infty
               \frac{4sx}{(s^2+x^2)^2}P(s)\,(f(s)-g(s))\,ds .
 \end{split}                                                       \tag{LQ.1}
$$
Here $\operatorname{fp}$ at $x>0$ is the symmetric finite part obtained on differentiating a principal value. These are the constant-angular-mode half-plane kernels and images. The factor two corresponds to summing two same-face maps. The sign on the two opposite inputs is the difference sign for signed variations of a single graph. Formula (LQ.1) is the entire model being studied, with neither an assertion of error for a physical pair nor any retuning.

For every sufficiently small fixed $a>0$ and every smooth $\mathbb R^2$-valued $H(t)$ flat at $0$ on a neighborhood of $[0,2a]$, we can choose $f,g$ smooth up to zero, with their signed Taylor expansions matching there and zero through any specified finite order. The function $f(1/w)$ is holomorphic for $\Re w>0$ and bounded there. Both heights decay at least as $s^{-6}$ at infinity. For these choices the inverse Laplace transform of $\mathcal D(1/w)/w^2$ equals $H(t)$ on $0<t<a$. This solves an entire **interval** of transform equations in this model. The main freedom is in allowing some higher even Taylor coefficients to change.

## LQ2. Two controls from the sine transform

Write
$$
                  S q(t)=\sqrt{2/\pi}\int_0^\infty q(v)\sin(vt)\,dv .
$$
On odd Schwartz functions restricted to the half-axis this is an involution by Fourier inversion. Decompose $H=c H_0+d H_1$. Seek two real odd Schwartz functions $q_0,q_1$ vanishing on $|v|<1$ with
$$
      S q_i(t)=\sqrt{\pi/2}\ H_i(t)/t,\qquad 0<t<a .               \tag{LQ.2}
$$
In addition any finite collection of even-power moments $\int_0^\infty v^{2j}q_i(v)\,dv$ can be imposed, including negative $j$.

Here is a direct construction of this freedom. Use a smooth even cutoff $\chi$ equal to zero on $[-1,1]$ and one outside $[-2,2]$, and another smooth even cutoff $B$ equal to one on $[-a,a]$ and zero outside $[-2a,2a]$. Both have values between zero and one. On the half-line in $L^2$ the operator
$$
                            K=B S(1-\chi)S
$$
has norm less than $1/2$ for small $a$, by the square-integral bound for the kernel of $B S(1-\chi)$ and unitarity of $S$. For an odd Schwartz extension $b$ of one right hand side in (LQ.2) put $Q=(1-K)^{-1}b$ and $q=\chi S Q$. Then $S q=b$ on the indicated interval. Since $K$ maps $L^2$ to compactly supported smooth odd functions with bounds in every finite norm, by differentiation under the finite $v$ integral, $Q$ and $q$ are odd Schwartz and depend continuously on $b$ in those norms.

To prove the independence of the moment adjustments let $P_0(v)$ be a finite linear combination of the indicated even powers annihilating all $q$ obtained with $b$ supported on $|t|>2a$. The function $\chi P_0$ on the positive axis has a smooth odd extension with polynomial growth. In this argument use the odd tempered-distribution dual of the same sine transform, with its half-line pairing convention. Then
$$
                       Z=(1-K)^{-t} S(\chi P_0)
$$
is an odd distribution supported on $[-2a,2a]$ by the annihilation. The transpose exists by the just proved continuity of the inverse on the odd Schwartz space. The identity $Z=S(\chi P_0)+S(1-\chi)S B Z$ gives
$$
                              S Z=P_0 \quad(v>2).
$$
But $S Z$ is entire and odd: use the sine pairing of a compactly supported distribution, or expand its kernel in its convergent power series on compact sets. The even Laurent polynomial on the right can equal this on a real interval only if both are identically zero, by continuation on the punctured complex plane and parity. Hence all coefficients vanish. The finite real moment map on the allowed adjustments is surjective, proving the assertion.

Set
$$
 U(v)=v q_0(v),\qquad V(v)=v^3 q_1(v),\qquad W(v)=(V(v)-U(v))/4
               \quad(v>0).
$$
The function $W$ may be extended oddly across zero, since it vanishes near zero. Choose the available moment adjustments so that
$$
  \int_0^\infty W(v)v^{-1-2j}\,dv=0\quad (0\le j\le3),\qquad
  \int_0^\infty W(v)v^{1+2j}\,dv=0\quad (0\le j\le J)
                                                                    \tag{LQ.3}
$$
for any prescribed $J$. These are just even-power moments of $q_0,q_1$. Define
$$
 \begin{split}
 F_+(w)&=-\frac{2}{\pi}\int_0^\infty \frac{v W(v)}{w^2+v^2}\,dv
        =-\sqrt{2/\pi}\int_0^\infty e^{-wt} S W(t)\,dt,\qquad \Re w>0,\\
 f(s)&=F_+(1/s),\qquad
 g(s)=F_+(1/s)-\tfrac12(U(1/s)+V(1/s)).
 \end{split}                                                       \tag{LQ.4}
$$
The Laplace representation follows by integrating the sine factor. It gives $\Im F_+(iv)=W(v)$ by Fourier inversion, and bounded holomorphy up to continuous boundary values. Since $W$ vanishes near zero, the first representation extends to a disk about zero, with $F_+(w)=O(|w|^8)$ by the negative moments. By integration by parts in the Laplace representation, $F_+$ has a complete uniform expansion at infinity in the closed right half-plane, in powers $w^{-2j-2}$ since $S W$ is odd. The positive moments in (LQ.3) kill the first $J+1$ coefficients, and arbitrary fixed derivatives admit the differentiated estimates by the same integral. Thus both real heights of (LQ.4) are smooth at zero with identical even jets, also compatible as signed jets. They decay as required at infinity.

## LQ3. Exact verification and failure of direct transfer

For $x=1/w$, $s=1/v$, put $N(v)=(c/v+d/v^3)F_+(v)$. The first integral with its prefactor in (LQ.1) divided by $w^2$ becomes $2J'(w)/\pi$ with
$$
 J(w)=\operatorname{pv}\int_0^\infty\frac{2vN(v)}{v^2-w^2}\,dv
      =\int_0^\infty\frac{2v\Re N(iv)}{v^2+w^2}\,dv .
$$
For the first equality with the differentiated integral one can change variables first in the ordinary principal-value antiderivative, or use that the asymmetric correction to a second-order pole from a smooth variable substitution cancels between the two endpoints: the two shifted deletion lengths have equal linear and opposite quadratic coefficients in the original deletion radius. The second equality follows by rotating the contour first upwards and then downwards, averaging the two half-residues at $v=w$, which have opposite signs. The expansion estimates of LQ2 remove the circular endpoints and justify the imaginary-axis limits. The second integral of (LQ.1) divided by $w^2$ has kernel $4wv/(\pi(v^2+w^2)^2)$. Thus the combined source for this kernel equals
$$
 \begin{split}
 (c/v+d/v^3)(F_+(v)-g(1/v))-2\Re N(iv)
   &=c\,U(v)/v+d\,V(v)/v^3\\
   &=c\,q_0(v)+d\,q_1(v).
 \end{split}
$$
Use the elementary identity
$$
       4wv/(v^2+w^2)^2=2\int_0^\infty t e^{-wt}\sin(vt)\,dt .
$$
The inverse Laplace transform is $\sqrt{2/\pi}\ t(c S q_0+d S q_1)$, equal to $H$ on $(0,a)$ by (LQ.2).

The direct attempt to repeat this proof in LT fails even at the first two actual pressure coefficients. By (Y.5) their directions, up to constants, are $c(\theta)$ and $L_0 c(\theta)$. Their determinant is
$$
                 \det(c,c'')=\partial_\theta\det(c,c') .
$$
It vanishes somewhere on the circle, and for the retained cosine data in U it changes sign across simple zeros. Hence the two independent scalar functions in (LQ.2) cannot be obtained by pointwise division, even for smooth prescribed small vector data. In addition the true angular terms of the operator and the two actual curved-wall inverses enter the necessary transform. The calculation in (LQ.1) has no bounds on their remainder or on the angular tails. Prescribing a density in this model does not implement an admissible shape variation in the true equation. The restricted constant-mode Laplace quadrant with genuinely constant leading angular data would have $L_0 c$ parallel to $c$ and would not give the required independent columns either. Therefore no positive-$T$ instance follows here.
