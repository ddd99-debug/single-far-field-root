# NVC46-4. A contraction over one moving segment

In NVC46-1 the bound $R'(x)\ge1/4$ in fact excludes nonconstant pairs on a common strictly convex graph. This applies to $\Lambda\le4$, and to all the supporting-endpoint cases there. More generally allow a strictly increasing positive function $R(x)>x$, $\sup R(x)/x<\infty$, $R'\ge1/4$, and the identity and growth needed for (3) in that note. Polynomial growth in log coordinates suffices.

Suppose $(f,\psi(f))$ were a nonconstant pair with $\psi$ differentiable strictly convex. Choose $g$ as in NVC46-1 §3. Set $\Delta(x)=f(x)-f(R(x))$. The last implication of (4) there gives $\Delta\ne0$ everywhere. Use the projected identity with $\mu=(1-Q)/2$, where $Q=R'(x)$. It yields
\[
     (R(x)-x)\,[\psi'(f(x))-\psi'(f(R(x)))]\,f'(x)
                          >\tfrac{2Q-1}{4}g(x)\ge -g(x)/8 .
\]
Convexity gives $0\le g(x)\le|\Delta(x)|\,|\psi'(f(x))-\psi'(f(R(x)))|$. Thus with the fixed sign $\epsilon$ of $\Delta$,
\[
 \epsilon f'(x)>-\frac{|\Delta(x)|}{8(R(x)-x)} .
\]
Integrate from $x$ to $R(x)$, and use $R(t)-t\ge R(x)-x-3(t-x)/4$ throughout that interval. We get
\[
    |\Delta(x)|\le\frac{\log4}{6}
           \sup_{x\le t\le R(x)}|\Delta(t)| .
\]
The coefficient is strictly smaller than one. Iteration contradicts any nonzero value since the iterated segments travel at most linearly in log coordinates and the growth there is polynomial. Negating the second coordinate treats a strictly concave graph. This argument uses the full moving derivative and does not assume a periodic or constant scaled cone.

## Countertest to improving the chart estimate alone

The lower Pick bound $1/\Lambda$ in NVC46-1 cannot be improved to $1/4$ for all $\Lambda$ using only univalent half-plane scaling charts with two-sided log slope bounds. For $0<\epsilon<1$ put
\[
                   B(s)=2^{1-\epsilon}s/(1+s)^{1-\epsilon}
\]
on the right half-plane with the real branch. It maps zero to zero, infinity to infinity, $1$ to $1$, and its log derivative $s B'(s)/B(s)=(1+\epsilon s)/(1+s)$ on the positive ray lies in $[\epsilon,1]$. It is univalent: the derivative of $\log B(e^z)$ on $|\Im z|<\pi/2$ has positive real part, hence its integral on any straight segment has nonzero divided difference. The imaginary part remains between $-\pi/2$ and $\pi/2$ since $\arg(1+s)$ lies between zero and $\arg s$ in either order. Exponentiation preserves injectivity. Koebe on disks of radius comparable to $s$ gives clearance comparable to $\epsilon B(s)$ along the whole positive ray.

For $R(B(s))=B(\Lambda s)$ one has
\[
    R'(B(s))=\Lambda \frac{1+\epsilon\Lambda s}{1+\epsilon s}
                \left(\frac{1+s}{1+\Lambda s}\right)^{2-\epsilon}.
\]
Take $s=\epsilon^{-1/2}$ and then $\epsilon\downarrow0$ to get $1/\Lambda$. This tests the local chart inference only. It is not a construction of a physical matching curve, nor does it assert realizability by a single global scattering chart at all scales.
