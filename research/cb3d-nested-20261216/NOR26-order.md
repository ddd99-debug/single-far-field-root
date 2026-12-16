# NOR26-1. The unsquared spin and the cyclic order constraint

Assume the physical single axial puncture alternative and use the finite synchronized diagram of N185, with $K_n,\ell,\Phi,d$ as in N183 and projections $x_i=\Phi(z_i)$. Work on its high-probability event with all the good terminal cells. Put $R=n^{1/100}$, $h=n^{-1/2}$ and $H=n^{-1/160}$ as there. Use angles $\theta_i$ of $z_i$ and signed entries $\sigma=\pm$. In particular $1-h\le |z_i|\le1$,
$|x_i-x_j|\ge\ell n^{-1/2000}$ for every pair of distinct vertices,
and $|x_i|\le C\ell$. The sole purpose of the following normalization is to retain the unsquared phases. There is no choice of a common radial branch for all the edges.

## The single-valued odd part

At nonzero $x,y$, decompose the continued total on the two radial marks $r^2=xy$ as
\[
 U_\sigma(x,y;r)=E_\sigma(x,y)+\frac{W_\sigma(x,y)}{r}.
\]
Here $E$ is the mean of the two determinations and $W$ is $r$ times their half-difference. These are symmetric single-valued functions on the punctured product. For $|x|,|y|\le R$ the bound $|E_\sigma|\le \exp(C(1+R))$ is uniform even at arbitrarily small coordinates. Indeed the actual prescribed exponentials are entire. For the scattered field the sum of its two radial determinations is given by the regular sine-kernel part of the physical sphere representation as in N171 §2. The squared range in that representation is $xy$ plus terms linear in the coordinates and bounded terms. The sine kernel divided by its range and its needed differentiated kernels are entire in the squared range and cost at most $\exp(C(1+R))$ on this region. The representation is continued by identity from the exterior germ. The regular part therefore contributes exponentially little at scale $e^n$ throughout the rectangles of N183. In particular we may work with the weighted odd part
\[
      Z_\sigma^{\rm odd}(x,y)
          =\sqrt{1/y-1/x}\,W_\sigma(x,y).                            \tag{1}
\]
The sign in (1) corresponds to the ratio $\sqrt{x-y}/\sqrt{xy}$. On each rectangle changing either initial square root changes both anchor contributions by the same sign. Transport through different rectangles will not be compared.

Write $\kappa(z)=1/\Phi(z)$ on the disk, univalent, with $\kappa(0)=0,\ \kappa'(0)=1/d$. Use the holomorphic square root
\[
                 A(z)=\sqrt{\kappa(z)/z},\qquad A(0)>0 .
\]
At the visited points of modulus one use the limits along the good arcs. These limits exist since $x_i$ has a finite nonzero limit there and the square root is continuous on a small disk about the limiting nonzero argument. Define
\[
  f_{\sigma i}=e^{-n} A(z_i)\sqrt{1-x_i}\,W_\sigma(x_i,1),             \tag{2}
\]
with the last square root near 1. No germ or angular ordering of other vertices occurs in (2).

## Comparison and signs

For each oriented edge $i\to j$ let $\Delta_{ij}$ be the counterclockwise difference $\theta_j-\theta_i$ in $(0,2\pi)$. With probability tending to one these differences are well-defined and, for some $c>0$ uniform on the fixed graph,
\[
   f_{\sigma j}
     = -i\,\exp(-i\Delta_{ij}/2) f_{\sigma i}+O(n^{-c})
                    \qquad(\sigma=\pm).                            \tag{3}
\]
At least one sign has $|f_{\sigma i}|=1+O(n^{-c})$ at every vertex. In particular for that sign
\[
      \Re(f_{\sigma j}\overline{f_{\sigma i}})
                        =-\sin(\Delta_{ij}/2)+O(n^{-c}).              \tag{4}
\]
These are additive errors. A strictly negative uniform expectation is not inferred when the angles may cluster.

To prove (3), first note that angles separated modulo $2\pi$ by at most $H$ give physical endpoint distance $O(\ell H^{1/4})$, contradicting the good event. Indeed connect each endpoint to radius $1-H$ on the radial segment and join by a circular segment there. The good-cell derivative bound of N183 gives this estimate, including for the neighboring cells by the enlarged-angle condition. Thus the angles are distinct. Fix representatives with $0<\theta_j-\theta_i<2\pi$.

Use the bent arcs in N185. Their lifts of argument $\theta_i(r),\theta_j(s)$ can be arranged with
$0<\theta_j(s)-\theta_i(r)<2\pi$ throughout the rectangle. For a difference at most $\pi$ increase the difference inward and otherwise decrease it inward. The change is less than $1/5$. At the corners $z_0,w_0$ near zero one has $|z_0|,|w_0|=O(d/R)$ and $|\Phi(z_0)|=|\Phi(w_0)|=R$. On the bidisk the holomorphic nonzero divided difference has a square root
\[
 D(z,w)=\sqrt{\frac{\kappa(w)-\kappa(z)}{w-z}},\qquad D(0,0)>0 .
\]
It is symmetric, with $D(z,0)=A(z)$. Thus on the rectangle use
$\sqrt{\kappa(w)-\kappa(z)}=D(z,w)\sqrt{w-z}$. The argument of $w-z$ lies between $\theta_j(s)$ and $\theta_i(r)+\pi$ in the interval of length less than $\pi$ with those endpoints, since the two vectors $w,-z$ lie on these rays. This fixes a continuous half-angle on the rectangle. At $z=z_i,w=w_0$ the half-angle factor is close to $i|z_i|^{1/2}e^{i\theta_i/2}$; at $z=z_0,w=z_j$ it is close to $|z_j|^{1/2}e^{i\theta_j/2}$. More exactly, including the divided difference, the two square roots equal
\[
  i |z_i|^{1/2}e^{i\theta_i/2} A(z_i)
              \sqrt{1-x_i/\Phi(w_0)},\qquad
    |z_j|^{1/2}e^{i\theta_j/2} A(z_j)
              \sqrt{1-x_j/\Phi(z_0)},                               \tag{5}
\]
with square roots near 1. For the sign, deform $w_0$ or $z_0$ radially to zero, with the opposite endpoint fixed. Along this deformation $\kappa$ of the small coordinate is $O(1/R)$ by the expansion at zero; the last factors remain near 1 and the half-angle interval stays valid. This also works with limiting endpoint arguments by continuity. The sign prescribed by the actual pair mark may reverse both formulas in (5); it cannot reverse just one.

By N183 and N185, at the two anchored corners described in (5) the sum of the two actual weighted values is $O(e^n n^{-c})$, in the transported determinations, because the terminal value vanishes. Replacing by (1) costs $O(\sqrt R\exp(C(1+R)))$. In the first of (5) the factor $\sqrt{1-x_i/\Phi(w_0)}W_\sigma(x_i,\Phi(w_0))$ can be transported to $\sqrt{1-x_i}W_\sigma(x_i,1)$ in the whole expression with error $O(e^n n^{-c})$. Indeed use the last-arc mixed increment estimate in N183 on the test annulus $1\le |T|\le R$. On this annulus the factor $\sqrt{1-x_i/T}$ is single valued near 1. Thus the sign in (5) persists under this comparison. Replacing the even part before or after transport makes only the same exponentially small error. Apply the argument at the other corner using symmetry of $W$. It follows that
\[
       i |z_i|^{1/2} e^{i\theta_i/2} f_{\sigma i}
        + |z_j|^{1/2} e^{i\theta_j/2} f_{\sigma j}
                              =O(n^{-c}).
\]
The size assertion follows by the anchor estimate of N185, or by comparing the contact sign and propagating (3); the factor $|z_i|^{1/2}$ differs from 1 by $O(h)$. This proves (3)–(4).

## Consequences on all cycles of the fixed graph

If $i_0,\ldots,i_m=i_0$ is any fixed cycle, set
$N=(2\pi)^{-1}\sum_{p<m}\Delta_{i_p i_{p+1}}$. This is the integer number of full counterclockwise turns made by using the positive angular increments. Applying (3) at the common large sign gives
\[
                    (-i)^m(-1)^N=1.
\]
In fact both sides are fourth roots of unity and the total error tends to zero for a fixed cycle. Thus a cycle has even length, and $N\equiv m/2\pmod 2$. For a four-cycle $N=2$; its four vertices cannot occur in either the direct or reverse cyclic order of the cycle itself. On a complete bipartite subgraph with at least two vertices of each color the two color classes must consequently be separated into two circular blocks: otherwise four alternating vertices give a forbidden four-cycle order. A spanning tree and its finitely many fundamental cycles suffice to obtain the compatibility simultaneously.

This argument does not assume any independence or product law of the visited angles. It concerns repeated holomorphic germs as vertices, and a coincidence of two values alone does not close a cycle. The two real wall ovals have not been shown to yield a cycle with prohibited order. The rectangle comparison is on the actual single-puncture alternative; it is not a general statement that mixed incident fields cannot have two walls.
