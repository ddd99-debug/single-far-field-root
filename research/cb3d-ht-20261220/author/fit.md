# Whole-wall searches with a forced interior control set

These calculations concern the single plane $p=e^{iZ}$ and the half-turn about the $Z$-axis. We tried to obtain the missing complex equalities in a single solve on a full graph, first with a common source sphere and then releasing its restriction on convergence. The interval test at the end goes beyond failure of the finite ansatz. It excludes every physical correction in explicit neighborhoods of all seven centres of the second run.

## 1. Moving graph and true volume

Write $u=(t,\sqrt{1-t^2}\sin\phi,\sqrt{1-t^2}\cos\phi)$, $t=u_X$. The field in the numerical search is even in $X$ and separately in $Y$, the wall only in $Y$. A point at $t>0$ on the first outside branch is exposed to the exterior of the rotated body. Use
\[
 b(t)=t/\sqrt{1+(t/\delta)^2},\qquad
 F_p(t,\phi)=\sum_{0\le m\le l\le J}p_{lm}\Re Y_l^m(\arccos t,\phi)
\]
with standard complex normalized harmonics and real coefficients. The subscript $p$ on $F_p$ denotes the parameter vector here, not a radiation coefficient. In mfs.py set
\[
    a=R\exp\{b(t)[1+\alpha t\tanh F_p(t,\phi)]\},\qquad
    a_R(t,\phi)=a(-t,\phi),\qquad \alpha=\operatorname{float}(0.45),
\]
where float means the exact stored binary64 value. These are positive analytic radial graphs on the sphere, also at the chart poles since the finite harmonics are restrictions of polynomials. They have exactly the crossing in core.md, with one circle $t=0$, radial slopes $\pm R$ there, angular gradients perpendicular to the circle and zero mean-graph gradient. The intersection angle is right. The entire material, wall and own exterior are connected, the common fluid is unbounded and connected, and the difference room is connected by the positive radial interval over a hemisphere. No auxiliary envelope is claimed as a smooth solid.

For $t>0$, the two log radii relative to $R$ are respectively at least $(1-\alpha)b(t)$ and at most $-(1-\alpha)b(t)$. Consequently any real parameter vector satisfies
\[
 |A\triangle RA|\ge 8\pi R^3(1-\alpha)\int_0^1 b(t)\,dt
 =8\pi R^3(1-\alpha)\delta^2(\sqrt{1+\delta^{-2}}-1)>0.
\]
This prevents loss of asymmetry and gives a fixed positive common core for each run. The source at the positive sample angles $(t_i,\phi_j)$ is at radius
\[
      R\exp[-b(t_i)(1+\alpha t_i)-\mathrm{depth}].
\]
All four copies under independent signs of the $X,Y$ coordinates are strictly inside both solids **throughout** the real parameter family by the same bound. Thus $p+\sum c_{ij}\sum_{\rm copies} e^{i|x-y_{ij}|}/|x-y_{ij}|$ has the correct equation and radiation in both entire exteriors, and no source there. Its missing condition is zero Dirichlet on one full wall, equivalent for this even trial field to zero on both. By R132 finite sources cannot serve as an exact solution. Here the geometry has also been tested independently of these sources.

## 2. Numerical method and failure of the original solve

Run parameters in order and the reproduction commands are in fit-inputs.txt. The first series fitA–fitE (trial.py) uses a different graph $\log(a/R)=b(t)+t^2 F_p$. Soft barriers use the grid and do not certify global ordering, so these five fits are only exploratory. For each angular row around $X$ the outgoing bases have degrees $l=m,m+2,\dots$ and real cosine factors. We eliminate the value and derivative at $r=R,t=0$ in each retained row by QR, using the angular Fourier coefficients $(2-\mathbf1_{m=0})i^m J_m(R)$ of the plane and their differentiated values. The Bessel formula follows by the Fourier expansion of $e^{iR\cos\phi}$. No such condition is counted on absent rows. The normalized outgoing radial basis is $h_l^{(1)}(r)/h_l^{(1)}(R_c)$ and $R_c=R e^{-\delta-.15}$. With $R=4,6,8,10,12$ even the independent grid root mean square errors were above one. This is a failed numerical centre search, with no statement that increasing $L$ cannot help. The preliminary unarchived-parameter run fit1.npz used a smaller barrier factor 10 and ordering factor .70 in place of 125 and .76, parameters $7,.37,14,4,10^{-5},24$. Its independent grid maximum was about $4.19$ and the sampled ordering target was violated. It is not used as input.

For the second series msA–msG we use the graph and four-copy sources in §1. Each method minimizes a complex least squares residual $A(p)c+b(p)$, where the rows include regularization, eliminating the complex vector at every real shape step. In the spherical method $c$ here is the vector of null-space coordinates after solving the two rows per angular order. For full column rank let $A=QT$ be a thin QR factorization. Differentiating the normal equation gives for $z=A c+b$, $D=(dA)c+db$,
\[
             dz=(I-QQ^*)D-Q(T^*)^{-1}(dA)^*z .
\]
This includes the moving projector term. Diagonal regularization supplies rank. The derivative comparison in the logs is only a floating point diagnostic. Smooth real shape parameters are stepped with least_squares on the two real rows. Training uses a Gauss–Legendre grid times midpoint angles, validation a different endpoint-including grid. The norms are sampled errors, not a certified surface norm. For example msE trained to about $0.543$ but the other grid found a point above $31$. None gave a small whole-wall centre for (8). The logs and parameter arrays are frozen. The independent proof below eliminates the possibility of a zero even if the field variables were left completely free in the indicated parameter balls.

## 3. Uniform physical test and certification

Take real $t\in(0,1)$ fixed at a value specified by the certificate. Write $F=F_{p_*}(t,\cdot)$ for a frozen centre and use the complex azimuth disk $|\phi-x|\le h=.18$. In a row $F=\sum v_m\cos(m\phi)$. We check the following bounds with $\rho=1/100$:
\[
\begin{split}
 h|F'(x)|-|F(x)|-\mathcal E-\rho (J+1)e^{Jh}/\sqrt{4\pi}
          &>\sqrt{1+(\pi/2)^2},\\
 \mathcal E&=\sum_{j=2}^5|F^{(j)}(x)|h^j/j!
              +\frac{h^6}{720}\sum_m |v_m|m^6\cosh(mh),\\
 b(t)>h,\qquad \eta=\alpha t b(t)/\sinh(2)&<\pi/2,\qquad
                   t\cos\eta>\sin\eta+\sinh h .
\end{split}                                                     \tag{32a}
\]
The parameter perturbation term bounds the change on the whole disk for $\|p-p_*\|_2\le\rho$ by Cauchy–Schwarz, $|\cos(m\phi)|\le e^{Jh}$ and the spherical addition identity summed over degrees through $J$. The Taylor remainder is bounded by $\mathcal E$ by integration along the radius. Thus for every $\xi$ in the closed rectangle $0\le\Re\xi\le1,\ 0\le\Im\xi\le\pi/2$ the equation $F_p(t,\phi)=\xi$ has exactly one disk root, counted with multiplicity, by comparison with $F'(x)(\phi-x)$ on its boundary. It is simple, depends holomorphically on $\xi$ locally, and is real for real $\xi$ by conjugation.

Follow the path $\xi=1+i\tau$ up to $\tau=\pi/2$, then $\xi=\tau+i\pi/2$ from $\tau=1$ down to zero exclusively. The initial preimage is on a real exposed arc of the first graph. Put $z=a u(\phi)$ on the resulting continuation of that arc. The real part of $\tanh\xi$ is positive, its imaginary part has modulus at most $1/\sinh(2)$ on the first segment, and $\tanh(\tau+i\pi/2)=\coth\tau$ on the second. Thus $|a|\ge R e^{b(t)}$ and $|\arg a|\le\eta$ with the specified lift. The characteristic circle
$\mathcal C_z=\{y\in\mathbb R^3:(z-y)\cdot(z-y)=0\}$ has centre $\Re z$, radius $|\Im z|$ and lies perpendicular to $\Im z$. The real and imaginary parts of $u$ are perpendicular of lengths $\cosh v,\sinh v$ with $\sinh v=\sqrt{1-t^2}\,|\sinh(\Im\phi)|$. It follows that the minimum radius on the circle is $|a|e^{-v}$, by the two endpoints in their plane, equivalently by squaring and using $|z\cdot z|=|a|^2$. Also $|\Im z|\le |a|(\sin\eta+\sinh h)$. So every point of this circle has length $>R$ and positive first coordinate, by (32a). It misses the rotated material, whose radius there is at most $R$. On the last segment $|z|\to\infty$ with $|z\cdot z|\ge |z|^2/\cosh(2h)$.

For completeness, if equality held, the physical field of the rotated body and its real-space conjugate would both vanish on the initial exposed arc by Rellich and the trace. Continue their Dirichlet Green representations along the path. The square roots of $(z-y)^2$ for all points $y$ on the rotated wall continue from the positive roots, with no zero, using the same roots in the two kernels. For large $z$ all radicands are in a disk of radius $O(|z|)$ about $z\cdot z$, disjoint from zero. By connectedness all roots then follow the same branch there, with moduli comparable to $|z|$ and imaginary parts varying by $O(1)$ across the wall. Hence the product of the two scattered terms is $O(|z|^{-2})$, since the opposite exponential factors cancel to bounded modulus and the fixed smooth conormals have finite norms. The incident factors have product one. This contradicts vanishing of both representations. This continuation proof is also the exposed-arc lemma of roots-arc.md, here with a nonlinear inverse and a parameter-uniform certificate.

**Interval inputs.** For msA–msG in order, $(100t,10^4 x)$ are $(83,15747),(29,16690),(29,16650),(29,18261),(68,11820),(29,2356),(77,20538)$. certify-ms.py reads the frozen arrays as exact binary rationals. With python-flint ball arithmetic at 180 bits it verifies all strict signs in (32a), and independently evaluates the actual finite outgoing sums at the indicated real wall points $(P/41,Q\pi/50)$. The two integers $P,Q$ are in the third and fourth columns of spec in that script. All seven wall moduli there exceed one. The smallest first-line excess after all allowances is above $0.22$. Raw output is certify-ms.txt. The certificate does not depend on a platform reproducing the optimizer floats, only on the stored finite inputs. The obstruction itself is independent of the auxiliary source representation and applies to every prescribed positive frequency and direction. This is not an exclusion of unrestricted graph changes, including ones outside the finite coefficient balls.
