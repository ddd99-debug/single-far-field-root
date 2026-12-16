# NCY43-02. Small geometric loss even along exceptional angles carrying diffuse log flux

Keep the expanding annular correspondence of NCY43-01 and any finite positive circle measure $\mu$ with (1) there. The outputs can be multivalued with arbitrarily many branch points accumulating on the outer circle. No smoothness of $L$ is imposed. In the estimates below, $t=t(x)\downarrow0$, and $t^{o(1)}$ in a two-sided estimate means the logarithm divided by $\log(1/t)$ tends to zero.

For $\mu$-a.e. $\zeta$ the following estimates hold uniformly for $|x-\zeta|\le t (\log(1/t))^4$ and all outputs $y_j=y_j(x)$. Fix $r_0>0$ small and include all $\rho\in[0,1]$. Then
\[
\begin{split}
 |\psi'(x)| &= t^{o(1)},\\
 |(\rho y_j)^2\psi'(\rho y_j)| &= t^{o(1)},\\
 |x(\rho y_j)\{\psi(\rho y_j)-\psi(x)\}| &= t^{o(1)} .            \tag{1}
\end{split}
\]
At zero the pole factors are removed by limits. The last two lines notably give a subpower upper bound on the **entire** physical radial leg length from $|\rho y_j|=r_0$ to $y_j$ when $|y_j|\ge r_0$, and the reciprocal distance of that whole leg from $a=\psi(x)$. Neither angular separation of arbitrary boundary points nor singleton impressions is assumed. This estimate applies to every branch on the actual incidence, regardless of cycles.

## 1. Logarithms with bounded scaled derivative

Here are the details justifying a logarithm estimate used below. On a fixed outer annulus let $f$ be holomorphic with
\[
                       t|f'(x)|\le C,\qquad
         \sup_{t=t_0}|f|\le C_0 .                                      \tag{2}
\]
The same conclusion for its real part holds for a harmonic function with the corresponding gradient bound. Uniformly for all such functions, and each fixed $\epsilon>0$, one has
\[
  |\{\theta:|\Re f(e^{-t+i\theta})|>\epsilon\log(1/t)\}|
                 \le C_\epsilon t^{c_\epsilon}                     \tag{3}
\]
for some $c_\epsilon>0$. Indeed put $u=\Re f$ and let $M(s)$ be the circular mean of $e^{\alpha u}$ at $t=s$, $|\alpha|\le1$. In logarithmic polar coordinates, harmonicity gives
\[
       0\le M''(s)\le C_1\alpha^2 s^{-2}M(s).
\]
Both $M(t_0)$ and $|M'(t_0)|$ are uniformly bounded. An upper solution is $C_2(s/t_0)^{-\gamma}$ with $\gamma(1+\gamma)=C_1\alpha^2$, with $C_2$ sufficiently large for each nonzero $\alpha$ to dominate the initial value and the negative initial derivative in the inward integration variable $t_0-s$. Comparison follows by the integral inequality with positive kernel on each compact subinterval. Thus $\gamma\le C_1\alpha^2$ and choosing $\alpha$ small of either sign gives (3).

Take $t=e^{-n}$. The derivative bound permits replacing any exceptional point by an angular interval of length $c t$ with threshold halved. Select disjoint intervals of this length whose fixed enlargements cover the exceptional set, and then enlarge them by a further factor $O(n^4)$ to test the indicated cones. Their enlarged union has $\mu$ measure at most $C_\epsilon n^5 e^{-c_\epsilon n}$ by (1) of NCY43-01 and (3). The same bound with a further polynomial factor holds for any polynomial number of functions with common constants in (2) at that scale. Interpolate between consecutive radii by (2) and use countably many $\epsilon\downarrow0$. Consequently $u=o(n)$ uniformly in those cones for $\mu$-a.e. angle, including the indicated finite lists depending on $n$.

## 2. Proper multigraphs preserve the needed bound

Set
\[
 B(z)=z^2\psi'(z),\qquad C(x,z)=xz(\psi(z)-\psi(x)).
\]
$B$ is nonzero holomorphic on the disk. The distortion theorem applied to $\psi$ off its pole on ordinary disks of radius comparable to $1-|z|$ gives $|B'/B|\le C_2/(1-|z|)$, using compactness near zero. For $x$ in the outer annulus and $|z|\le |x|^\lambda$ the two partial logarithmic derivatives of $C$ are bounded by $C_3/(1-|x|)$ and $C_3/(1-|z|)$, respectively. Indeed $|x-z|$ is bounded below by a fixed multiple of **both** distances to the circle. Applying the univalent covering theorem on small disks about each point disjoint from the other bounds $|\psi'(x)/(\psi(x)-\psi(z))|$ and its $z$ counterpart. If $z$ is near zero use the bounded pole removal for $z\psi(z)$ and boundedness of $\psi(x)$, with $|\psi'(x)|\le C/(1-|x|)$ by Cauchy. These estimates remain valid with a slightly reduced separation constant.

For fixed $\rho$ take each of the symmetric sums
\[
        \sum_j \log|B(\rho y_j(x))|,\qquad
        \sum_j \log|C(x,\rho y_j(x))| .                             \tag{4}
\]
Each is harmonic by the nonzero holomorphic product. Each has gradient at most $C_4/t$ uniformly in $\rho$. To see this, fix $x_0$, let $R\asymp t(x_0)$ be small enough for the disk about $x_0$ of radius $R$ to lie in the original annulus, and consider the finite Blaschke product with zeros at the $d$ outputs over $x_0$. Along the correspondence the maximum log modulus of that product at all outputs is subharmonic in the disk. This follows on unramified disks and by removal at branch values, using its bounded upper bound. At the center it is at most $\log|x-x_0|+O(1)$: a cluster of $m$ outputs at a point differs from its central value by $O(|x-x_0|^{1/m})$ by the local root equation and the product has a zero of order at least $m$ there. Comparison gives the bound $\log(|x-x_0|/R)$. Hence for $|x-x_0|<\eta R$ each output is within pseudohyperbolic distance $\eta^{1/d}$ of an original output. By continuity of the multiset they occur in the same numbers in the connected clusters of those small balls. Match outputs arbitrarily within each cluster. The matched hyperbolic distances are at most $C_d\eta^{1/d}$ for small $\eta$, and this remains true after multiplication by $\rho$. Using small hyperbolic segments between the matched pairs and moving $x$ by $O(\eta R)$ retains the reduced separation bound above. Thus the oscillations of the sums (4) on this disk are uniformly bounded. The harmonic derivative estimate gives the claim.

On any fixed intermediate circle the values of (4) are uniformly bounded by compactness and separation. To make the estimates uniform in $\rho$ discretize $1-\rho$ in dyadic steps down to $e^{-n}$ and include $\rho=1$. There are $O(n)$ tests. Between successive samples use the derivative estimates in $z$: the variation of each logarithm is bounded by integrating $C|y_j|/(1-\rho|y_j|)$ and using $1-|y_j|\ge c e^{-n}$ on the relevant input band.

## 3. Individual derivatives

The second sum in (4) now gives the last line of (1) individually since $C$ is uniformly bounded above. For the first sum in (4) one needs to prevent cancellation between large positive and negative logarithms. Here is a separate argument. The single function $u(z)=\log |B(z)|$ satisfies (2), hence (3). At scale $n$ consider the disk region $1-|z|\ge c e^{-n}$ and $|u(z)|\ge\epsilon n$. Its projection to the boundary by arcs of radius $C_5(1-|z|)$ about the radial angles has length at most $C_\epsilon n e^{-c_\epsilon n}$. Indeed (2) forces $1-|z|\le e^{-c'_\epsilon n}$ there. Sum (3) on the relevant dyadic depth bands, expanding intervals by fixed factors using (2) exactly as in §1. Let $E_n$ be the resulting enlarged arcs, including these neighborhoods for every such $z$. Its Poisson integral is bounded below by an absolute positive constant at every such $z$ by the disk Poisson formula.

For each of the discrete $\rho$ above, $\sum_j P1_{E_n}(\rho y_j(x))$ is nonnegative harmonic. Its circular means on the collar are bounded by $C|E_n|$ uniformly in the radius and $\rho$, by the two-interior-circle argument of N281. Thus the presence of even one large individual $|u|$ costs exponentially small length. Positive harmonic Harnack on disks of size comparable to $t$ enlarges the exceptional test to angular intervals and adjoining radial bands, without needing labels near a branch value. Equivalently at a point of a radial band with a large output test, this sum has a fixed lower bound at a fixed-factor disk on the central circle of that band. The same cone and measure covering as in §1, and interpolation in $\rho$, give the middle line of (1). The first line follows directly from §1 for $\log|B(x)|$. This proves all the assertions.

The singular measure may be arbitrarily slowly singular. The estimates are in powers of the input depth, without comparing a small power loss with a power of the output height. They do not assert that an inner holomorphic correspondence must be proper.