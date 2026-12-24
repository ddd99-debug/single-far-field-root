# A strict geometric energy test for a putative single-plane collision

Fix $k>0$ and $d\in S^2$ in advance, and $p=e^{ikd\cdot x}$ with coefficient one. Each of two distinct sound-soft materials is bounded, nonempty, open, path connected, with compact connected embedded smooth one-sided complete boundary and connected own exterior. The total solves $(\Delta+k^2)U=0$ and equals $p+s$ in its entire own exterior with zero Dirichlet trace, where $s$ is outgoing, with leading term $e^{ik|x|}F(\hat x)/(4\pi|x|)$. Put $G_j=\mathbb R^3\setminus\bar j$, $\Gamma_j=\partial j$, $E$ the unbounded common-fluid component, $\Omega=\mathbb R^3\setminus\overline E$ and $\Sigma_j=\partial E\cap\Gamma_j\cap G_l$ for $l\ne j$. Assume either of these geometries.

* N has $\bar A\subset B$.
* X has overlapping open materials, with the double-wall points on $\partial E$ forming a nonempty finite union of transverse smooth intersection circles. Hidden intersections and bounded joint fluids are unrestricted.

Use all complex Dirichlet eigenfunctions $e_j$ at $k^2$ on $Q_j=\Omega\cap G_j$, independently on every component, with empty or nonresonant spaces zero. Let $\mathcal R$ consist of the outer densities $r|_{\Sigma_j}=\partial_n e_l$, where $n$ points out of $\Omega$. Define
\[
 M(r)=\int_{\partial\Omega}r\bar p,\qquad
 \Pi(r)=\frac{k}{16\pi^2}\int_{S^2}\left|\int_{\partial\Omega} r(x)e^{-ik\omega\cdot x}\,dS_x\right|^2d\omega .
\]
For a center $o\in\Omega$, put $X=x-o$, $R=|X|$, $\chi=R-d\cdot X$, $\beta=X\cdot n$, and
\[
 H_o(r)=\int_{\partial\Omega}\beta |r|^2,\qquad
 L_o(r)=\int_{\partial\Omega}(1+ik\chi)r\bar p,\qquad
 C_o=2k^2\int_\Omega(1-d\cdot X/R)\,dx+
 \inf_{w|_{\partial E}=-e^{-ikR}p}\int_E|\nabla w|^2\,dx .
\]
Surface measures are understood. Use complex functions $w\in L^6(E)$ with weak gradient in $L^2$, and Sobolev trace. Average $H,L,C$ over any finite nonempty set of centers with strictly positive weights of sum one, writing the averages without subscripts.

Then $\mathcal R$ is a finite dimensional subspace of $L^2(\partial\Omega)$, and $H+\lambda\Pi$ is positive definite there for all sufficiently large real $\lambda$. A match of the complete complex far fields forces $\mathcal R\ne0$ and for **each** such averaging and **each** real $\lambda$ giving positive definiteness,
\[
 \boxed{\displaystyle
 \max_{0\ne r\in\mathcal R}
 \frac{|L(r)+i\lambda M(r)/2|^2}{H(r)+\lambda\Pi(r)} > C .}                 \tag{A}
\]
Thus a non-strict reverse bound for even one choice excludes the pair. In fact the same physical $r$ gives $2\Re(L+i\lambda M/2)(r)-(H+\lambda\Pi)(r)>C$ for all the choices.

As a non-vacuity assertion for each fixed $k,d$, there are strictly nested resonant pairs for which the space of real-valued shell eigenfunctions has real dimension three (its complexification is used throughout the tests), $\Pi$ is positive definite on $\mathcal R$, $M$ is not identically zero there and already $\lambda=0$ with one center gives strict reverse inequality even on dropping the exterior infimum in $C$. One may take arbitrary sufficiently small smooth normal deformations of the outer sphere of a suitable concentric example, adjusting the inner wall in a fixed six-parameter family, retaining these properties. Here sufficiently small may be taken in $C^3$.

There is a second test on the same trace space. For $Y=X/R$, $c=d\cdot Y$ set
\[
 H_o^\#(r)=\int_{\partial\Omega}(Y\cdot n)|r|^2,\qquad
 L_o^\#(r)=\int_{\partial\Omega}(1/R+ik(1-c))r\bar p,\qquad
 C_o^\#=4\pi+2k^2\int_\Omega(1-c^2)/R .
\]
Use finite averages as before. The same positive definiteness for large $\lambda$, the same strengthened necessary inequality and (A) hold with these three replacements. The same examples can be chosen with strict reverse inequality for this second test as well.

Moreover if the two materials match for the common modified input $p+\int_{S^2}e^{ik\omega\cdot x}h(\omega)\,d\omega$, $h\in L^2(S^2)$, then $\mathcal R\ne0$. Put $\tau=\|h\|_2$. For each averaged point test and $\lambda$ giving $D=H^\#+\lambda\Pi>0$ as a form on $\mathcal R$, put
\[
 A_*=\max_{r\ne0}|L^\#(r)+i\lambda M(r)/2|^2/D(r),\qquad
 B_*=\max_{r\ne0}\Pi(r)/D(r)
\]
on that space. Then
\[
 C^\#\le16\pi^2\tau^2+
          (\sqrt{A_*}+2\pi|\lambda|\sqrt{B_*/k}\,\tau)^2 .                 \tag{Q}
\]
Thus $A_*<C^\#$ gives a strictly positive lower bound on the norm of any common angular correction. The pure experiment remains the target.

The assertion is a necessary condition and an exclusion test. It does not assert that every N or X pair violates the test.