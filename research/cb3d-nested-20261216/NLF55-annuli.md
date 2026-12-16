# NLF55-5. Two annuli with only finitely many double points up to the closed bidisk

This note and NLF55-6,7 are a test for the proposed proof mechanism. They do not construct physical scattering solutions. We refine the geometric model of N68 and NOP54-7 so that genuine single-high order and pure far-end tests can be imposed later.

## 1. Geometry

Use $x=z+i\rho$, $y=z-i\rho$, $X=1/x$, $Y=1/y$, and the closed unit disk as the omitted continuum in the two physical charts. Choose two distinct angles $0<\alpha_1<\alpha_2<\pi$ away from the endpoints. For each $j$ take a smooth even nonnegative periodic function $g_j$ of mean one supported on small closed arcs centered at $\pm\alpha_j$, positive on their interiors with all four closed arcs disjoint. They may be chosen as translated copies of even bumps followed by normalization. Write $g_j=1+2\sum_{n\ge1}g_{j,n}\cos nt$. Use the formulas of N68 after rotation, for large lengths $L_j$:
\[
 \begin{split}
 f(\zeta)&=\zeta+L+4L\sum_{n\ge1}g_n\,
            \frac{\sinh(n(\zeta+L))}{\sinh(2nL)},\\
 X&=e^{-f(\zeta)},\qquad Y=e^{-f(-\zeta)},\qquad
        \zeta=s+it,\quad -L\le s\le L,\quad t\bmod 2\pi .
 \end{split}                                                        \tag{1}
\]
The index is suppressed when considering one annulus. Let $u(s,t)=\Re f(s+it)$. Then $u$ is harmonic, zero on the left boundary, $2Lg(t)$ on the right, strictly positive inside and smooth up to the boundaries. Evenness in $t$ is built into (1). On the left half the harmonic difference $u(-s,-t)-u(s,t)$ is strictly positive, by its boundary values $2Lg(t)$ and zero. As in NOP54-7 it dominates $c(s+L)$ on $-L<s<-L/2$, whereas $u(s,t)\le C(s+L)$ there. Hence the strict active expansion holds. On the right the roles switch.

On $-L\le s\le0$ one has $|f'-1|\le C L e^{-L}$ by the series, and this bound also holds with a different constant on a fixed small enlargement across $s=0$. The exponential projection $X$ is one-to-one there. Indeed $\Re f'>0$ on the lifted convex strip implies injectivity by integrating $f'$ on each segment, and $f(\zeta+2\pi i)=f(\zeta)+2\pi i$ deals with the exponential. Thus each open left half is embedded, including up to its own boundary. Its analogue for the right is obtained using $Y$. A left half cannot meet a right half in the open product off the middle curves, by the strict ordering of the moduli. Each middle curve has $Y=\bar X$ and in physical coordinates is a real analytic radial graph of radius $\exp(L+O(L e^{-L}))$, with the same control in every fixed derivative order relative to the radius. The two radial graphs are strictly nested for $L_2>L_1+1$ sufficiently large. They are the only ties. The signed real graphs rotate to smooth embedded spheres because of the reflection in $\rho$ and the nondegenerate radial graphs. In particular these two geometric bodies have exactly the material, full-boundary and exterior connectivity in the problem. No assertion about the physical fields is made here.

The projections are bounded away from zero on the two closed annuli, by compactness. At least one projection is on the circle at each boundary point, so the open surfaces are proper in the open bidisk. Their boundary left graphs are of the form $Y=F_j(X)$, smooth on an entire closed outer collar, holomorphic on the open collar. Use the derivative bound and the boundary angular diffeomorphism for this description. The right graphs are their exchanges. On the left graphs $|F_j(e^{i\theta})|<1$ holds exactly on the ordinary arcs, differing from the prescribed arcs by a small orientation-reversing perturbation of order $O(L_j e^{-2L_j})$. Those of the two annuli are disjoint. Thus the ordinary marking is single even with both annuli retained, and each annulus contributes one active root on the full outer collar.

## 2. Avoiding accidental endpoint alignments

We can choose $L_1,L_2$ as above so that no endpoint of any of the ordinary arcs of the left boundary is a coincidence of the two left graphs. For this, set
\[
      h_j(t)=\sum_{n\ge1}g_{j,n}\sin nt.
\]
At every endpoint $t_0$ of a bump of family $j$, the value of $h_k(t_0)$ for the other family $k$ is nonzero for sufficiently small supporting arcs. Indeed on a set separated from those arcs the sum is the convolution by $\tfrac12\cot(t/2)$, with angular measure normalized to one. This follows by first summing with a radial factor and then letting that factor tend to one away from the support. As that other family concentrates equally at $\pm\alpha_k$ its value tends to
\[
 \tfrac14\left(\cot((t-\alpha_k)/2)+\cot((t+\alpha_k)/2)\right).
\]
The latter is nonzero near $\pm\alpha_j$ since $\sin(\pm\alpha_j)\ne0$. Fix such bumps. There are finitely many endpoints. Choose a real $\kappa>1$ so that $h_1(t_0)-\kappa h_2(t_0)\ne0$ at all of them. Take $L_1=L$, $L_2=\kappa L$. On the left boundary the two arguments of $(X,Y)$ are
\[
          -t+O(L_j e^{-2L_j}),\qquad
          t+4L_j h_j(t)+O(L_j e^{-4L_j}).
\]
These follow directly from the two hyperbolic quotients in (1), with smooth fixed data. At the $X$ of an endpoint of either family, the other parameter is the same $t_0$ up to $O(L e^{-2L})$ modulo the period. Thus the argument difference of the two $Y$ values is
\[
           4L(h_1(t_0)-\kappa h_2(t_0))+O(L^2e^{-2L}).
\]
For each of these finitely many nonzero slopes the proportion of $L\in[R,2R]$ within argument distance $\eta$ of a multiple of $2\pi$ is at most $\eta/\pi+O(1/R)$. Choose $\eta>0$ first with the sum of these proportions below one, then take arbitrarily large $R$ to avoid all coincidences as claimed.

## 3. Finiteness and local structure

Every left-left intersection on the boundary must be in common joint arcs, by disjointness and the preceding choice. Both $F_j$ extend holomorphically across an open joint arc by circle reflection, explicitly $1/\overline{F_j(1/\bar X)}$ on the outside. The functions are distinct on their common collar, since their ordinary supports differ. Hence such intersections are isolated with finite order, including from the interior. The same holds for right-right intersections. Inside the bidisk, the annuli are embedded and distinct, so their intersections are isolated with finite order. For example if the local germs coincided then the set of coincident germs would be open and closed along the connected smooth proper annulus, by the local identity theorem, forcing identical real middle curves.

A left-right intersection on the closed bidisk can only occur on the joint torus. There the derivative of each forward graph in its angular parameter is strictly greater than one. To see this, on the input radius use $u(-s,-t)-u(s,t)\ge c(s+L)$ and its zero value at the joint point. The ratio of the inward output and input derivatives of the two log heights is at least $1+c/\partial_s u(-L,t)>1$. By holomorphy up to the boundary this is exactly the derivative of the angular output with respect to the angular input. In the exchanged graph use the other angular coordinate. Thus in comparing $Y=F_j(X)$ and $X=F_k(Y)$ the derivative of $F_k(F_j(X))-X$ is nonzero at the coincidence, including at an endpoint. The compositions are defined on the closed inner side near the meeting, since each graph maps that side into the disk. The zero is isolated there, for the first-order expansion is nondegenerate. This covers even intersections between the two ends of the same annulus. In the compact union of the closed parametrizations there are consequently only finitely many points at which more than one local branch occurs.

Locally around each such point the branches are smooth up to the closed bidisk, holomorphic on its inside, and graphs in one or the other coordinate. On each branch the product of the defining factors of the other branches has only a finite order zero at the meeting. This last assertion follows from the finite intersection orders just proved and the explicit factors $Y-F_j(X)$ or $X-F_j(Y)$ on boundary pieces. At a simple interior point one uses either nonramified coordinate as graph parameter. Along either whole annulus there is a consistent square-root determination
\[
                h(\zeta)=\exp(-(f(\zeta)+f(-\zeta))/2),
                      \qquad h^2=XY ,
\]
positive on its real middle curve and invariant under interchange. At a meeting the determinations of different branches need not agree. They will not be identified.
