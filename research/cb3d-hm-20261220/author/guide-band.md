# The noncircular test on actual smooth finite bodies

HM author proof. Keep the aperture definitions of guide-complex.md except where stated. The regular matrix below also treats transverse cutoffs. The long-core limit used for the physical conclusion is (T61)–(T65) in rooms-oblique-tube.md.

## 1. One matrix through every internal cutoff

Let $P$ be the spectral projection onto the full $F$ with $\lambda_j\le k_+^2$, $P_c=1-P$ and $B_c=B P_c$. Everywhere on $K$, including thresholds, put for $a\in F$
$$
 \begin{split}
  v&=(M+B_c)^{-1}(-\Delta_D-k^2)a,\\
  U_0&=a-B_c^{-1}P_c v,\qquad
  \mathcal G(k)a=U_0-K_kv .                                      \tag{L25}
 \end{split}
$$
Here $B_c^{-1}$ acts only on $P_c$ and $-\Delta_D$ is the Dirichlet realization. This is a full infinite-dimensional solve with a finite set of right sides. It has no branch point on the band. Indeed $B_c$ has no threshold on the band and $M+B_c$ is coercive up to a finite-dimensional correction, with strict imaginary sign on every nonzero vector for real $k>0$. Thus it is invertible just as in (L4). The analyticity of $M$ and the inverse series give holomorphic continuation to a neighborhood of the entire band. It also continues to the first quadrant and positive imaginary axis by positivity of the real parts there, with a finite-dimensional correction if needed. At the positive imaginary axis $M$ itself is strictly positive. On $K$ the physical relations are simply
$$
      Mv=(-\Delta_D-k^2)U_0,\quad
                  P_c v=-B_c U_0 .
$$
They force (L25) with $a=P U_0$, even when a threshold mode of $U$ is affine along the tube.

When no threshold is present the ranges of (L20) and (L25) coincide by these two relations and their converse. The input spaces have the same dimension and the parameter conversion is bijective: from $a$ form $s=(M+B)v/2$, and from $s$ take $a=P B^{-2}Mv$. These formulas also apply at every positive imaginary frequency. Thus the Laurent-ideal proof with the columns of (L25) shows under (L19) that the two failures in (L21) together, now for $\mathcal G$, occur at most at a finite set of frequencies in $K$. A threshold is not automatically a failure. A small singular value in a truncated matrix is not a test of failure.

## 2. Quantifiers for the physical exclusion

Fix a smooth planar disk $D$, a positive compact band $K$, and a compact subset of it on which there is no real unit direction with $e^{ikd'\cdot u}\in\mathcal G(k)F$. It suffices to rule out just the specified direction if it is fixed. There exist **fixed** numbers $H<\infty$ and $\delta>0$ with the following effect. Allow any smooth planar disk $D'$ with
$$
      D_{-\delta}\subset D'\subset D_{+\delta}
$$
where the subscripts denote the inner and outer signed distance offsets. Take any smooth finite height on $\bar D'$ with
$$
 f|_{\partial D'}=0,\quad\partial_{n_{D'}} f=1,\qquad
 f\ge H\ \text{on }D_{-\delta},\qquad f\ge-\delta\ \text{on }D'.   \tag{L26}
$$
There is no (O4) at any of those frequencies and directions. Consequently there is no physical mirror match for **any** completion satisfying oblique.md §1, including those with a hidden disk and arbitrary remaining exposed faces. The cap may grow without bound and $D'$ may oscillate without a common derivative bound. The only compact set of frequencies here is the one fixed before choosing the two constants.

Indeed failure gives $(H,\delta)=(j,1/j)$ counterexamples. Pass to converging frequencies and real directions. Use the actual mixed totals with coefficient one. The theorem of rooms-oblique-tube.md gives an infinite-entrance limit with the requisite polynomial growth and energy derivative. Section 1 of guide-complex.md and the cutoff formulation (L25) then give the forbidden plane at the limiting parameters. For genuine equal-data pairs the same implication from (O4) uses only the lower subgraph and exterior plane as stated in oblique.md. In particular the threshold exclusion does not involve inverting a zero axial wavenumber.

By §1, one may remove arbitrarily small neighborhoods of a fixed finite set in $K$ and apply this result for all remaining frequencies and all directions simultaneously if (L19) holds. Both every genuine ellipse (guide-ellipse.md) and every smooth disk having a nonempty boundary arc containing no analytic subarc (hm95-traces.md) meet (L19). In the latter case the normal trace is nonzero on an open part of that arc for every nonzero finite sum, so it cannot be confined to a straight line. The circle uses the separate all-frequency angular test. These exclusions apply at fixed real $k$ as stated, or after scaling a chosen geometry by the appropriate positive factor. No variation of physical illumination is used in passing to (L26).

## 3. A low-channel test requiring no hypothesis on the contour

Here is one direct use of the physical end flux, supplementing the meromorphic test. At the infinite-tube limit
$$
                \Im(v,U_0)=0.                                    \tag{L27}
$$
Indeed the lower hemisphere flux is exactly zero for each finite graph, by the real equation on the whole region above it with the true Dirichlet cap and homogeneous exterior Neumann face. The smooth convergence on that hemisphere in the proof of (T63) passes this identity to the limit. Integrate on the lower half-ball to get (L27), with first-slot conjugation. The traces at the joining disk lie in the energy spaces already proved.

Suppose there is no threshold at $k$ and at most one **distinct** transverse eigenvalue below $k^2$. There cannot be a match limit, whether or not (L19) holds. In every closed channel $v_j=-b_j U_{0,j}$ with $b_j>0$. The imaginary pairing in (L27) therefore vanishes also on the remaining open space. Using $Mv=(-\Delta_D-k^2)U_0$ and the common scalar on this one open space gives $\Im(v,Mv)=0$. This contradicts strict negativity unless $v=0$. Then $U_0=0$ since there is no threshold, whereas $U_0=p+K_kv=p$ is nonzero. If the only possible nonclosed channels are exactly at threshold, the same argument uses just the zero threshold multiplier, giving $v=0$ and $U_0=p$ in that threshold eigenspace, impossible by its boundary value. Thus (L26) excludes the compact frequency ranges strictly below the second distinct transverse frequency, for **every** smooth disk, with no simple-spectrum hypothesis. The endpoint with an open channel and a cutoff together has not been included by this argument.

This last test uses a real terminal wall that returns zero net imaginary flux. Allowing an uncontrolled incoming field in the positive tube would invalidate the test. With multiple distinct open momenta the two weighted fluxes are different and the argument stops. The real poles of guide-smooth.md are a check on that distinction.
