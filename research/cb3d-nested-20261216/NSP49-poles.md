# NSP49-06. The number of one-sided simple angular poles of a sum of univalent functions

Let $P=\sum_{i=1}^q P_i$ on the disk, each $P_i$ univalent; nonzero complex coefficients can be incorporated in the individual functions. At distinct circle points $\xi_j$ let $m_j:\mathbb H\to\mathbb D$ be Möbius with $m_j(\infty)=\xi_j$. Suppose
\[
             \lim_{s\to\infty} e^{-s} P(m_j(i e^s))=c_j             \tag{1}
\]
and the $c_j$ are nonzero and contained in a common open half-plane through the origin. Then there are at most $q$ of these points.

This gives a restriction on a nondegenerate tangent of NSP49-01. If the intrinsic output primitive, expressed in an output half-plane chart, has a nonzero linear angular asymptote $H(v)=C v+o(|v|)$ at infinity in each nontangential sector, then the angular preimages of that target with finite positive dilation are at most the number of active terms. Indeed at each such point the normalized output has asymptote $i b_j e^s$ along the indicated radius with $b_j>0$, by the angular derivative rule. Thus (1) holds with a common phase. This applies to a pole after any fixed choice of output Cayley chart. No pole asymptote is assumed for a general true pressure germ.

## 1. Logarithmic image area

It suffices to exclude any fixed finite set with more than $q$ points. For each $P_i$ choose a finite omitted point $d_i$ (the image cannot be the whole plane by Liouville applied to the bounded inverse). Define the holomorphic logarithm $g_i=\log(P_i-d_i)$. It is univalent and its image is disjoint from its nonzero translates by $2\pi i\mathbb Z$. Therefore the area of the part with $0<\Re g_i<L$ is at most $2\pi L$, by integration of the vertical slices. Also
\[
                   (1-|z|^2)|g_i'(z)|\le4                          \tag{2}
\]
by the distortion disk at $P_i(z)$, since $d_i$ is missing.

Write $v=x+iy$ with $|y|<\pi/2$, and
\[
      G_{ij}(v)=g_i(m_j(i e^v)),\qquad U_{ij}=\Re G_{ij}.
\]
For any fixed $0<\theta<\pi/2$, the $G_{ij}'$ are uniformly bounded on $|y|\le\theta$ by (2). At sufficiently large $x\ge x_0(\theta)$ these half-strips have disjoint images in the original input disk for distinct $j$. For $L>0$ denote by $[u]_L$ the truncation to $[0,L]$. The disjointness and the logarithmic area bound give, for each $i$,
\[
    \sum_j\int_{x\ge x_0,\ |y|\le\theta}
                  |\nabla[U_{ij}]_L|^2\,dx\,dy\le2\pi L .           \tag{3}
\]
This uses the conformal Jacobian of the logarithm, with truncation only on the real part.

## 2. A pair of full-growth channels has opposite phases on most intermediate scales

Take any $S_n\to\infty$. Pass to a subsequence for which all
\[
             U_{ij}(s S_n)/S_n\ \longrightarrow\ u_{ij}(s)
                   \quad (0\le s\le1)
\]
uniformly, by (2) and the fixed initial values. At a fixed $s>0$ call $(i,j)$ active if $u_{ij}(s)\ge s$. By (1) every $j$ has an active incident $i$. An $i$ has at most two active $j$: if three, put $L=sS_n$ in (3). For every one of these three and every $|y|\le\theta$, the real truncation rises from a bounded value at $x_0$ to $L-o(L)$ at $L$, by the derivative bounds. Its horizontal energy on the interval is at least $L-o(L)$ by Cauchy–Schwarz. Choose $\theta>\pi/3$, contradicting (3).

Suppose there are two active $j,j'$ at a value $s=s_0$. For both channels the same lower estimate now saturates (3) as $\theta\uparrow\pi/2$. Explicitly for $L=s_0S_n$, on their two rectangles $[x_0,L]\times[-\theta,\theta]$ we have
\[
   \sum_{\ell=j,j'}\int
       |\nabla[U_{i\ell}]_L-(1,0)|^2
                         \le (2\pi-4\theta)L+o_\theta(L).
\]
This follows by expanding the square and using the two horizontal increments. On every fixed narrower central strip the integral divided by $L$ thus tends to zero by using larger $\theta$ first, with a bounded initial segment immaterial. It follows that
\[
                       u_{ij}(s)=u_{ij'}(s)=s
                                 \quad(0<s<s_0).                   \tag{4}
\]
In detail integrate the squared error over a fixed strip, select a horizontal line with $o(L)$ error integral, and apply Cauchy–Schwarz to every initial segment. The uniform derivative bound transports these estimates to the center line. The truncated limit is strictly between its cutoffs on compact subintervals, proving (4) before truncation too.

Consequently on any fixed compact subinterval $J\subset(0,s_0)$ and fixed narrower strip $|y|\le\theta'<\pi/2$, truncation is inactive for $x/S_n\in J$ eventually. In each of the two channels,
\[
             \int_{\{x/S_n\in J,\ |y|\le\theta'\}}
                     |G_{i\ell}'(x+iy)-1|^2dx\,dy=o(S_n).           \tag{5}
\]
In particular if several such pairs are selected at the same $s_0$, take one common $x_n/S_n$ in any subinterval of positive length compactly inside $(0,s_0)$. We may choose the $x_n$ so all the translated $G_{i\ell}'(x_n+v)$ tend locally uniformly to one in the full strip. Indeed for each compact rectangle use averaging over translations in (5) and the holomorphic mean value bound with a buffer, then a slow diagonal choice over rectangles. Therefore locally uniformly for $w\in\mathbb H$,
\[
 \frac{P_i(m_\ell(e^{x_n}w))-d_i}
      {P_i(m_\ell(i e^{x_n}))-d_i}\ \longrightarrow\ w/i .          \tag{6}
\]

For a selected pair one needs opposition of the two directions at **equal physical moduli**. The logarithms of the two moduli at the same $x_n$ are $x_n+o(S_n)$ by (4), but may have unbounded difference. Thus (6) at identical $x_n$ by itself is insufficient.

Choose first a fixed smaller interval $J_1$ inside the averaging interval and choose the common $x_n$ also so that, in every selected channel, the real map $x\mapsto U_{i\ell}(x)$ has an increasing effective range near that $x_n$ *on the physical log scale*. More precisely we need good profiles (6) both at $x_n$ and, for channel $\ell'$, at some $x_n'$ satisfying $U_{i\ell'}(x_n')=U_{i\ell}(x_n)$. The good $x$ in each channel fill the averaging interval up to length $o(S_n)$ by (5), with a common slowly improving tolerance on increasing compact rectangles. The bad $x$ there have images of length $o(S_n)$ since the real maps have bounded derivatives. The values $U_{i\ell}(x_n)$ for $x_n/S_n\in J_1$ are inside the range of the other interval by (4). The preimage in $J_1 S_n$ of a set of length $o(S_n)$ also has length $o(S_n)$: on the averaging interval $\int |U_{i\ell}'(x)-1|\,dx=o(S_n)$ by (5) and interior estimates. For a measurable target set $E$ integrate $1_E(U)U'$ by a Lipschitz primitive to bound the signed integral by $|E|$, then add the error integral to recover the preimage length. Hence one can select $x_n$ with all the required equalizations. Disjointness of the univalent images of the two channels and (6), now at **equal moduli**, implies that these two directions, at $x_n$ and the equalizing $x_n'$, are opposite up to $o(1)$, by the open mapping theorem and Rouché.

In general this proves opposition at equal moduli, not at identical $x_n$. We will use this precise assertion in the next step without assuming that the phase changes between $x_n'$ and $x_n$ are small.

## 3. Propagating signs over a finite tree

At $s_0=1$ form the finite bipartite graph of active pairs, with one class the $q$ functions, and the other the specified pole points. If the pole class has more vertices, some connected component has more poles than functions. Connectivity and degree at most two on the function side force a tree in this component, with one more pole than functions and exactly two incident poles at every function. On a sufficiently small fixed interval $J\subset(0,1)$ close to $1$ no previously inactive pair becomes active, by strict inequality and finiteness. All pairs in the tree remain active by (4). Thus the terms of (1) outside the incident functions of a tree pole are exponentially small after dividing by $e^x$ for $x/S_n\in J$. This statement holds uniformly on each smaller closed interval in $J$.

Contract each function to an edge of the tree of poles. Root at a pole and orient towards it. All references to “most” scales mean outside a set of length $o(S_n)$ on every closed subinterval inside $J$ of positive length. All estimates can use a slightly larger interval still inside $J$. At a leaf the only incident function has value $c_j e^x+o(e^x)$ uniformly. At its opposite end the direction is therefore close to $-c_j/|c_j|$ on most scales, by the equal-modulus opposition of §2. In using it with a good set rather than one selected sequence, the exceptional lengths are still $o(S_n)$ by the same image and preimage argument. The scale at the other end has $x'/S_n-x/S_n=o(1)$ by (4). The fixed subtraction $d_i$ is negligible uniformly on these intervals.

For the induction rotate the common half-plane of (1) so that every $c_j$ belongs to an open sector about the positive real axis of half-width $\theta_0<\pi/2$. Allow a fixed sequence of finitely many increasing sector widths still below $\pi/2$. Suppose that at a nonroot pole the incoming values on most scales lie in the opposite sector with one of these widths. Their sum, subtracted from $c_j e^x+o(e^x)$, has direction in the corresponding positive sector with arbitrarily small extra slack and has real part bounded below by a positive multiple of $e^x$. This is the contribution of the unique parent edge there. Transfer its sign to its other end by equal-modulus opposition on most scales, increasing the width within the chosen finite slack. The transfer of an exceptional set of length $o(S_n)$ again uses §2. This works without upper bounds on the individual magnitudes relative to $e^x$. At the root all contributions are consequently in the opposite sector on most scales, contrary to (1). This proves the theorem.

Only the equal-modulus statement of §2 is used. In particular an $o(S_n)$ change of logarithmic radius has not been treated as a small change of complex argument. The pressure pole condition for the tangent application is additional information; neither innerness nor the single-body radiation estimates alone have supplied it.
