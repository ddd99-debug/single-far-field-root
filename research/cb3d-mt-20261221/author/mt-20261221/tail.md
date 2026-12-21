# Finite blocks tested on observations they never fit

Here is a uniform propagation estimate, including the angular loss. The shape is held fixed throughout each test. Take the compact radial budget of sector.md with $P=b e_z$, $D=1/4$ and a fixed phase. Let $\Lambda=\pi/12$. We may also use any compact smooth family with the same local cone margin and uniform access to infinity through common exterior balls. In the latter case choose the initial $D$ to fit the uniform cone and fix it before sampling.

**Bound.** If all pairs of the prescribed schedule through $N$ pass, then on a fixed real mirror disk away from the wall,
$$
 \sup|L_A|+\|F_A-F_{MA}\|_{L^2(S^2)}\le C N^{-c}
$$
with positive constants independent of $N$ and the member. The same estimate holds on any fixed compact subset of the common exterior, for the projected difference $\Re(\eta W)$ and any bounded number of its derivatives, provided there are uniform cleared paths. Only the real projection is claimed in the near field here. Omitting any fixed prefix changes the constants. With a different fixed schedule specified below one obtains $C\exp(-cN^{1/12})$ instead. In either case an independently certified lower bound on a test quantity gives a finite cap. These estimates do not supply such a lower bound for every class.

## More angular room near the crossing

The key is to keep the original interval lengths but weigh their zeros in a wider sector. We use the strictly subcritical half-angle $\pi/5$. For all $0\le\lambda\le\Lambda$ and small enough $u_0>0$ the cylinder used in sector.md with $0.59$ replaced by $0.75$ stays in the exterior, since
$$
 0.995\cos\Lambda-0.75\sqrt{1+\sin^2\Lambda}>0,\qquad \tan(\pi/5)<0.75-1/200.
$$
Taylor's estimate with a uniform quadratic bound on the local graph proves this statement. Choose $D'>D$ sufficiently large once and for all. As before, now
$$
 \widetilde g_\lambda(w)=\frac{f_{e_\lambda}(1/(D'+w^{2/5}))}{1+w}
$$
has a common bound $C_0$ on the right half-plane, since $4/5<1$. For a passed pair with $j$ sufficiently large its positive real zero in this **new** coordinate lies between
$$
 \big[(2j)^{1/3}+D-D'\big]^{5/2},\qquad
 \big[(2j+1)^{1/3}+D-D'\big]^{5/2}.
$$
These intervals are distinct, of location comparable with $j^{5/6}$. Every such zero costs at least $c_1 j^{-5/6}$ in the negative logarithm of the Blaschke factor uniformly on $|w-1|\le1/4$. If the whole block $N/2\le j\le N$ passes, the tested angle $\lambda_m$ has at least $c N2^{-m}$ such zeros for $2^m\le N/16$ and large $N$. On a fixed complex disk about $\ell_*=(D'+1)^{-1}$ in length,
$$
 |f_{e_{\lambda_m}}(\ell)|\le C_2\exp(-c_2 N^{1/6}2^{-m}).                 \tag{T1}
$$
This argument uses no smallness in a boundary trace.

## Interpolation and propagation

The points $P+\ell_* e_0^*$ with $e_0^*=e_z$ have uniform fluid clearance. Complexify both mirror variables in a fixed small polydisk by the layer formula and its Schwarz conjugate. The bounds from sector.md, or compactness of the pulled-back solutions, give a uniform bound $C_3$ there. Thus after shrinking the length disk the functions in (T1) are holomorphic with this bound in $|\lambda|\le a$ for some $a>0$. Ignore a fixed number $m_0$ of early angles so that the remaining ones have $|\lambda_m|\le a/8$. Use $M=\lfloor(\log_2 N)/12\rfloor$ consecutive angles starting at $m_0$. On $|\lambda|\le a/8$ the Lagrange polynomial has modulus at most
$$
 C M(C'(m_0+M)^2)^M \exp(-c N^{1/12})
$$
because the minimum gap is bounded below by $c'/(m_0+M)^2$. The holomorphic interpolation error is bounded by $C (2/7)^M$, from Cauchy's formula on $|\lambda|=a$ with the product of the node differences in the numerator and the corresponding contour differences in the denominator. This proves the power bound on a fixed complex mirror bidisk by the inverse function theorem for polar coordinates at $\ell_*>0$.

Write $V=\Re(\eta W)$, so $V|_{x=0}=0$, $\partial_xV|_{x=0}=2L_A$. Its series in $x$ has term
$2x^{2l+1}(-\Delta_{\parallel}-1)^l L_A/(2l+1)!$. On a smaller mirror bidisk of clearance $d_*$ the Cauchy bound on the numerator's differentiated part is at most $C N^{-c}3^l(2l)!\max(1,d_*^{-2l})$. Thus on a fixed small ball $|V|\le C' N^{-c}$. Continue over a chain of balls in the fluid from that ball to an annulus enclosing the solids. For radial graphs the ray along $e_z$ to infinity and a full annulus suffice. A fixed compact portion of the path has positive uniform clearance by compactness, so the number and radii may be fixed. For detail, $e^s V(X)$ in four real variables is harmonic. The squared spherical mean at radius $r$ is a sum of nonnegative multiples of $r^{2l}$ by the orthogonality of homogeneous harmonic degrees, hence logarithmically convex in $\log r$. Applying this at three nested radii, then bounding the supremum on a smaller ball by the mean on a larger sphere by the Poisson formula, propagates a fixed positive power of the small bound per step using a uniform bound on the largest ball. Fixed smaller-ball derivatives obey the same estimate. Compactness bounds both parts of $W$ on the annulus. On a sphere there, writing $Z=\Im(\eta W)$, the conserved flux is
$$
 \frac{\|F_A-F_{MA}\|_2^2}{16\pi^2}=\int (V\partial_r Z-Z\partial_r V)\,dS.
$$
The asserted conclusion follows after reducing $c$. No complex near-field estimate was inferred by continuing one part as the other.

## Alternative schedule (distinct from the main experiment)

For the dyadic interval $[2^n,2^{n+1})$ cycle through $M_n=2^{\lfloor n/12\rfloor}$ equally spaced points of $[0,a_*)$ with spacing $a_*/M_n$, where $0<a_*<\min(a/8,\Lambda)$. Reserve the even indices within each block for these cycles and the odd ones for the original 2-adic prescription applied to $(j+1)/2$ (retain the weights and endpoints of the actual $j$). This scheme is fixed once. The odd subschedule gives harmonic divergence for every original direction, so the limiting criterion of sector.md holds without alteration. In any sufficiently large full block the even subschedule has at least $c\,2^n/M_n$ successes per grid point. In (T1) this gives $\exp(-c 2^{n/12})$. Reduce the grid by taking every $2^q$-th node for a fixed large $q$. For $M=M_n/2^q$ the Lagrange growth bound is now only $C_4^M$, with $C_4$ independent of $q,n$. Indeed the denominator at node $i$ is $(a_*/M)^{M-1}i!(M-1-i)!$, and the numerator is at most $(a/4)^{M-1}$. Take $q$ large enough to absorb this growth. The contour error is still $O((2/7)^M)$. The subsequent propagation preserves the exponential form, changing constants. Use the last complete block for arbitrary $N$. No existence of a sequence paying either schedule is inferred.
