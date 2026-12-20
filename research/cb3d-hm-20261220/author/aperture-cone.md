# A restriction on the true negative Cauchy data from a positive graph of arbitrary height

HM author proof. This couples the two stages of (4). All quantities may be tested on *each fixed real projection*, as well as on the complex total. The extra inequality survives when both the height and the slope of the unknown positive graph are free. The companion construction in aperture-sign.md uses it in a regime where every constant real phase passes two simpler pressure signs.

## 1. Geometry and quantities

Let $x$ point into the hidden half across the aperture $I$. Let $Q=Q_-\cup I\cup Q_+$ have the decomposition of ports.md. The negative chamber has measured face $\Sigma$ and remaining graph wall $\Gamma_-$ on which the outward $n_x\ge0$. Assume $Q_-\subset\{-L<x<0\}$. The only positive part is the true upper graph chamber $Q_+=\{u\in I,0<x<f(u)\}$ with $f>0$ inside, $f=0$ along its rim. The graph is smooth up to that rim. The negative body of the room need not be a graph. It can have several measured openings, folds and handles. Use piecewise Lipschitz boundaries with smooth open faces and the traces of the actual field as in ports.md. At a true return $w$ is a Dirichlet mode, smooth up to each face from the room, with the actual $\beta$ on $\Sigma$.

Use $w$ itself or $\Re(\eta w)$ with any unit $\eta$ and change $\beta,g,h$ by the same projection. In the latter case project **after** recovering the two Cauchy data $g=w|_I$, $h=w_x|_I$ in (6). Define
$$
 \begin{array}{ll}
 M=\int_I |g|^2,&R=\Re\int_I h\bar g,\\
 D=\int_I (|h|^2+k^2|g|^2-|\nabla_u g|^2),&
 S=-\int_\Sigma n_x|\beta|^2,\qquad
 B=\int_\Sigma(-x)n_x|\beta|^2 .
 \end{array}
$$
All normal vectors here point out of the respective chamber at the outer wall. For a match by the actual unit plane every projection is nonzero on every open chamber. Otherwise continuation in the genuine connected own exterior would contradict the nondecaying incident sinusoid.

## 2. The return identity

For all $s\ge0$ one has exactly
$$
 D-2s R+s^2 M
 = \int_{\Gamma_+}\frac{n_x|q|^2}{(1+sx)^2}\,dS
  +4s\int_{Q_+}\frac{|w_x-s w/(1+sx)|^2}{(1+sx)^3}\,dX,          \tag{A1}
$$
where $q=\partial_nw$. To prove it, take
$$
 J=2\Re(\bar w_x\nabla w)-e_x(|\nabla w|^2-k^2|w|^2).
$$
Its divergence is zero and its flux on a zero face is $n_x|q|^2$. Integrate the divergence of $(1+sx)^{-2}J$ in $Q_+$. The bottom normal is $-e_x$. This gives $D$ as the indicated boundary term plus $2s\int_{Q_+}aJ_x$, with $a=(1+sx)^{-3}$ and $J_x=2|w_x|^2-|\nabla w|^2+k^2|w|^2$. From Green and one further integration,
$$
 \int_{Q_+} a(|\nabla w|^2-k^2|w|^2)
    =-R-\tfrac32s M+6\int_{Q_+}a\,s^2(1+sx)^{-2}|w|^2.
$$
Expanding $2\int a|w_x-s w/(1+sx)|^2$ gives $2\int a|w_x|^2+2sM-6\int a\,s^2(1+sx)^{-2}|w|^2$. Substitution proves (A1).

The right side is strictly positive, by the graph and Cauchy uniqueness on an open patch. Consequently
$$
                         D>0,\qquad R\le\sqrt{MD} .                \tag{A2}
$$
The latter is strict if $M>0$, by minimizing on $s\ge0$ for $R>0$ and using $D>0$ otherwise. If the maximum available height is known one can strengthen (A1) without knowing the actual wall. Its volume integral without $4s$ is at least
$$
               \int_I \frac{|g(u)|^2}{f(u)+s f(u)^2/2}\,du
$$
by integrating the derivative of $w/(1+sx)$ on each fiber with weight $(1+sx)^{-1}$ and applying Cauchy–Schwarz. One may replace $f$ here by any upper bound. The minimum comparison (A2) uses no such information.

## 3. Consequence measured on the negative face alone

Integrate the flux of $J$ and of $(-x)J$ on $Q_-$. Now the aperture normal is $+e_x$, and the unweighted energy integral equals $R$. Therefore
$$
 D=S-\int_{\Gamma_-}n_x|q|^2,\qquad
 R=2\int_{Q_-}|w_x|^2+B+\int_{\Gamma_-}(-x)n_x|q|^2 .            \tag{A3}
$$
The necessary signs $S>0$ and $B< H_0 S$ for any $H_0\ge\sup f>0$ also follow by using weights $1$ and $H_0-x$ on the complete room. There is a further necessary inequality,
$$
                          \boxed{\quad B < L S/8 .\quad}            \tag{A4}
$$
Indeed the vertical energy below the disk is at least $M/L$ by integration up from $-L$ with the field extended by zero across the other faces. The zero extension is legitimate on $\{x<0\}$ by the zero traces. Equations (A2)–(A3) give $B\le\sqrt{MS}-2M/L\le L S/8$ by maximizing in $\sqrt M$. The first inequality is strict for $M>0$, and for $M=0$ the last one is strict. This is an upper limit on positive $B$, even for arbitrarily high positive closing walls.

Equivalently the real symmetric two-by-two matrices formed by $S$ and $L S/8-B$ on the two true pressure quadratures must be positive definite. There is no spectral multiplicity assumption. The stronger (A1)–(A3) retain the actual negative traces. Before any such comparison the pressure must come from the filled body's own exterior problem. Nothing here allows choosing an independent pressure phase at different points.

In particular these inequalities apply to every member of the constructions with a true aperture, without dropping the hidden normal derivative from $D$. If the positive chamber overhangs, (A1) remains an identity, but the pressure integral there need not be positive. This is the exact reason that (A2)–(A4) are not unrestricted CB conclusions.
