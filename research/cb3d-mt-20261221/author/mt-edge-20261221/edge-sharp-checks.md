# Two tests of the scope of one-point and four-arm arguments

## 1. A genuinely divergent one-point rank example

This supplies the nonanalytic choice mentioned in **edge-sharp-sparse.md**, §8. In straight coordinates set
$$
 h(u)=u^2\int_0^\infty\frac{e^{-t}}{1+u^2t}\,dt,
 \qquad H(u,s)=h(u)(1+s^2)+\sum_{n\ge3}2^{-n}
                         u^{\lceil n\log(e+n)\rceil}s^n .
$$
Differentiation under the integral to every fixed order is justified by an exponential times a polynomial on a bounded real $u$ interval. The formal series of $h$ is
$\sum_{j\ge0}(-1)^j j!\,u^{2+2j}$ and is divergent. The error before term $j$ is at most $j! |u|^{2+2j}$ by the finite geometric expansion. For degree cutoff $m-1$ take the first omitted even degree at least $m$. On the real unit disk the resulting bound is at most $C^{m+1}\sqrt{m!}\,|(u,s)|^m$, since $(j!)^2\le (2j)!$ and the first omitted degree is at most $m+1$ apart from the initial small cutoffs. The $s^2$ multiple obeys the same estimate with two degrees shifted. The last converging sum is analytic on a fixed bidisk. This proves the critical estimate (A2) with room to spare. The sparse exponents have zero upper density and all other rows have rank one. At $s=0$ the determinant of the graph Hessian is $2h h''=4u^2+O(u^4)$, so the sheet is not developable. This is a prescribed graph example for the exclusion, without a claim of matching.

## 2. A nontrivial exact local union with all comparison jets

This test uses the comparison of (AR3a) and the exact meridian potential of **edge-sharp-four.md**, §2. It demonstrates why the remaining rotational mean is a genuine issue for a purely local four-arm argument. It is not a global scattering counterexample.

Fix $0<\mu<2/3$ and a symmetric sector $|\arg\zeta|<\psi$ where $3\pi/4<\psi<\pi/(2\mu)$ and $\psi<\pi$. Take
$$
             f(\zeta)=\exp(-\zeta^{-\mu})
$$
on the branch real on the positive bisector. It is flat to all orders on every slightly smaller closed sector. With $c_1$ from (F3) at angular order one, solve
$$
 F(\zeta,w)=f(\zeta)-\int_0^\zeta\!\!\int_0^w
                      c_1(\xi,\eta) F(\xi,\eta)\,d\eta\,d\xi
$$
on the small sector times an independent small disk by iteration along radial segments. The $j$-th term is bounded by $|f(\zeta)|(C|\zeta w|)^j/(j!)^2$, since $|f(t\zeta)|\le|f(\zeta)|$ for $0<t\le1$. Thus $F=f(\zeta)+O(|\zeta w||f(\zeta)|)$ and differentiation gives flatness of every fixed order on smaller sectors at $w=\bar\zeta$, also by Cauchy estimates. Set
$$
 W(\rho-b,x)=F(\zeta,\bar\zeta)+F(\bar\zeta,\zeta),
                 \qquad \zeta=\rho-b+ix .
$$
The two terms are conjugate by the real coefficients and the chosen branch. Their sum is real, even in $x$, and satisfies the meridian equation with $m=1$. Consequently
$$
                 \mathcal U=\rho^{-1/2}e^{i\theta}(V+W)
$$
is a genuine local three-dimensional Helmholtz field. Its entire seam jet, including both phases of every derivative, is that of the reference. Its transverse pressure slope has the same nonzero winding.

The scalar real equation $V+W=0$ gives smooth perturbed sheets through all four arms. Indeed near either tangent line put the normal coordinate equal to $t$ times the signed tangent coordinate $s$, and divide by $s^2$. In a small fixed $t$ interval the quotient of $W$ extends smoothly and flatly through zero for both signs of $s$. The quotient of $V$ has a simple root in $t$ at the origin by its quadratic term. The real implicit function theorem gives the desired smooth wall with a flat change from the analytic reference on both sides. The opposite wall is its mirror by evenness. The full local fluid union lies in the chosen sector for small radii because the arms have their original tangents. This verifies the two true zero traces on all four arms locally, with the two hidden ones interpreted as boundary traces.

The exposed sheet really changes. On the positive first reference arm $\zeta=g(s)$, the phase of $f(g(s))$ is $s^{-\mu}$ times a function tending to a strictly positive constant, using the tangent angle $\pi/4$ and the chosen orientation. On a sequence tending to zero this continuous phase equals $2\pi$ times integers. At those points $W=2|f(g(s))|(1+O(s^2))$ is nonzero. Thus all the formal comparison jets and the exact local equations do not force the unperturbed reference graph.

The impossibility of using this particular field globally in the original experiment follows already from the rotation identity. The infinitesimal rotation $\mathcal X$ about the $x$ axis satisfies $(\mathcal X-i)\mathcal U=0$ in an open fluid region. If the field came from the true plane with $d$ perpendicular to this axis, this identity would continue throughout the connected own fluid by commutation and unique continuation. It would give $\mathcal U(Q_\gamma X)=e^{i\gamma}\mathcal U(X)$ on every large sphere centered on the axis. At a point of that sphere on the rotation axis itself it would force zero. The actual total there is a plane of modulus one plus $O(1/|X|)$, a contradiction. This last step uses the physical incident and outgoing conditions, which the local construction never provided.
