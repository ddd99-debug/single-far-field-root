# NOP54-1. Full two-point Green reciprocity with the unique ordinary output

Use the same real disk chart and finite expanding case as NLG49-1. Denote the reduced retained normalized curves by $\mathcal C$ and their two disk projections by $X,Y$. Write $t=-\log|\cdot|$, $m=\min(t(X),t(Y))$, $P_x(\xi)=(1-|x|^2)/|\xi-x|^2$, $d\ell=d\theta/(2\pi)$. Let $M$ be the actual ordinary mark set with $b(\xi)$ its unique interior output, as in NLT43-4 and NLG49-1. Put
\[
        G(x,y)=\log\left|\frac{1-\bar y x}{x-y}\right|,\qquad
        F(x,y)=\sum_{z\in\mathcal C:\ X(z)=x}G(y,Y(z)).
\]
The fiber sum counts full normalization multiplicities. In particular it is not a sum over only the expanding outputs on the outside annulus. Then in locally integrable distributions and for area-a.e. $(x,y)$ in the disk product,
\[
 F(x,y)-F(y,x)=
       \int_M\big[P_x(\xi)\,G(y,b(\xi))
                     -P_y(\xi)\,G(x,b(\xi))\big]\,d\ell(\xi).       \tag{1}
\]
The identity here does not yet need the higher moments. It holds also componentwise when the retained part is exchange invariant and the mark set is restricted accordingly. The terms with both projections dying have zero value in this particular test. They are still present in the computation, not identified with ordinary stops.

## Proof

Take smooth test densities $f,g$ compactly supported in the disk and put
\[
                   U(z)=\int G(z,x) f(x)\,dA(x),\qquad
                   V(z)=\int G(z,y) g(y)\,dA(y).
\]
They are smooth with zero boundary data and bounded first derivatives. In particular $|U|+|V|\le C t$ and
\[
     -\partial_n U(\xi)=\int P_x(\xi) f(x)\,dA(x),
\]
with ordinary outward normal on the disk. The expression $F$ is locally integrable by positivity, comparison of these potentials to $t$, and NLG49-1 (1). Indeed $\sum_{X=x}t(Y)$ has a locally bounded upper majorant and all summands are nonnegative. Smooth nonnegative compact cutoff tests in the two variables then suffice.

On the compact superlevel $m>s$ apply Green's second identity with $U(X),V(Y)$. For all sufficiently small $s>0$, the boundary has separate cuts $t(X)=s$ and $t(Y)=s$, by the assumed tie-free collar. Choose regular radii as in NLT43-5. The integral of
\[
                  U(X)\Delta V(Y)-V(Y)\Delta U(X)
\]
over that surface divided by $2\pi$ tends to the pairing of the left of (1) with $f(x)g(y)$. This is the change of variables with projection multiplicities and the exchange symmetry of the retained components. Absolute integrability follows first for nonnegative dominating tests by the preceding bound. The Laplacians here are taken on the surface, so the two conformal Jacobians occur in their respective terms.

On the $X$ cut, the term $-V(Y)\partial_n U(X)$ tends after integration and division by $2\pi$ to the first term on the right. Indeed write the cut with $X=e^{-s}\xi$. The flux derivative and arclength combine into the radial derivative with the factor $e^{-s}d\theta$ in that projection. The finite family of active $Y$'s converges as an unordered multiset a.e. to its actual endpoints by N281 and NLT43-5. The only nonzero contribution to $V(Y)$ is the unique ordinary output on $M$. We used smooth data at the other input. The $Y$ cut gives the second term with its minus sign by exchange.

For the residual term $U(X)\partial_n V(Y)$ on the $X$ cut we give the necessary control of all velocities. On the finite proper collar
\[
           D(X)=\sum_j |Y_j(X)|^2\le d,\qquad
           \Delta D=4\sum_j|Y_j'(X)|^2
\]
in local distributions with the multiplicities. The normalized local power series across ramification show local integrability of the derivative squares, and no extra atom occurs there. Equivalently integrate by parts with a pulled test on the normalization. Since the circular mean of $D$ is bounded and convex in log radius, integration of its second derivative on an outer subannulus gives
\[
       \int_0^{s_0}s\int_{\mathbb T}
                       \sum_j |Y_j'(e^{-s}\xi)|^2\,d\ell\,ds<\infty .
\]
One can integrate first on $[\epsilon,s_0]$ against $s-\epsilon$, using boundedness of the mean and taking $s_0$ a regular point of the convex function. Thus along regular $s\downarrow0$ chosen together for both projections,
\[
           s^2\int\sum_j |Y_j'(e^{-s}\xi)|^2d\ell\longrightarrow0.
\]
The residual is bounded by a constant times $s\int\sum_j|Y_j'|\,d\ell$, hence tends to zero along these cuts. On the other cut exchange gives the analogous vanishing. Passing in Green's identity proves (1) for product tests, hence in distributions and a.e. as stated.

There was no use of differentiation at a terminal boundary angle or of continuation through the missing continuum. Formula (1) is stronger than information from only $F(x,0)$: it includes the opposite projected values even when there are extra ties or nonsplit branches. It does not assert strict positivity of its skew difference.
