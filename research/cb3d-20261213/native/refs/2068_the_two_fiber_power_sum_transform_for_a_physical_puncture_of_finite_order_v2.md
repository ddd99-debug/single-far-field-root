# A power sum transform for a simultaneous divisor at a physical puncture

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the notation of the Appendix on the full complex unit quadric \(\mathcal Q\), and suppose the measured scattered wave continues to all real points off the centre \(o\). Take one irreducible hypersurface \(D\) of simultaneous zeros, reduced, for example one carrying an open piece of the physical wall. In centred coordinates with incident phase normalized to one, write the scattered part multiplied by \(t\) as
\[
 \sum_{\ell\ge0} Z_\ell(kt)t^{-\ell}H_\ell(\omega),\qquad
 Z_\ell(b)=e^{ib}\sum_{i=0}^\ell\frac{2^i(\ell)_i}{(2\ell)_i}\frac{(-ib)^i}{i!}.
\]
Here \(H_\ell\) are complex homogeneous harmonic polynomials and the factorials in parentheses are falling, with ratio one at \(i=0\). Assume for some \(g>1\)
\[
                 |H_\ell(z)|\le (C_K/\ell^{1/g})^\ell
                 \quad(\ell\ge1,\ z\in K)                            \tag{1}
\]
on every compact set. Write \(b=(g-1)/(g+1),\ a=1+b\). For integers \(l>g\) define
\[
                   S_l(\omega)=\sum_{(t,\omega)\in D}t^l .
\]
Use fibre intersection multiplicities throughout. Put \(h_l=\deg_{\mathcal Q}S_l\), the minimum polynomial degree, with \(-\infty\) for zero.

For any complex null pair \(v,u\) with \(2v\cdot u=1\), put \(\omega(y)=yv+u/y\) on \(\mathbb C^*\). For each \(x\ne0\) let \(Y(x)\) be the multiset of \(y\ne0\) such that
\[
                  (y/x,\omega(y))\in D.
\]
Fix an integer \(p>g\) and use integers \(j>2p\).

1. \(S_l\) is polynomial of degree \(\le b l+a\), with locally uniformly summable absolute powers. The multisets \(Y(x)\) are discrete with bounded modulus. For \(x\ne0\) their power sums are polynomials in \(x\) given exactly by
\[
       P_j(x;v,u)=\sum_{y\in Y(x)} y^j
          =\sum_{l\ge p}\frac{j}{l}\,x^l
                   [y^{l-j}]\,S_l(yv+u/y).                           \tag{2}
\]
Only \((j-a)/(1+b)\le l\le(j+a)/(1-b)\) can contribute. Moreover for \(R\ge2,\ R/2\le|x|\le2R\),
\[
       \sum_{y\in Y(x),\, |y|\le T}|y|^j
                 \le C_j R^{C_*} T^j\qquad(T\ge1),                  \tag{3}
\]
uniformly on compact families of frames. Here \(C_*\) is independent of \(j\).

2. Infinitely many \(S_l\) are nonzero. Put
\[
                 \kappa=\limsup_{l\to\infty} h_l/l \in[0,b].
\]
There are arbitrarily large \(j\) for which \(P_j\) has degree \(L_j\) in \(x\) over the frame variety, with \(L_j/j\to1/(1-\kappa)\) along this sequence. Its top coefficient has degree \(o(j)\) in the choice of complementary vector in the following sense. Put \(V(s_1,s_2)=(s_1^2-s_2^2,i(s_1^2+s_2^2),2s_1s_2)\). Write \(v=V(w)\) and \(u=V(q+z w)\) with \(-4\det(w,q)^2=1\). The top coefficient is polynomial in \(z\) of degree \(d_j=o(j)\). For fixed \(j\) in this sequence, off a finite set of projective directions of \(w\), every fixed \(A>0\) and \(|x|=R\) one has
\[
       \max_{|z-z_0|\le R^{-A}} |P_j(x;v,V(q+z w))|
                          \ge c_j R^{L_j-A d_j}                    \tag{4}
\]
for large \(R\), uniformly on compact frame sets avoiding these exceptions and for bounded \(z_0\). Constants can depend on that compact set. No uniformity in \(j\) is claimed.

3. A useful finite-rank test follows. Suppose on a nonempty open set of frames all sufficiently high shifted Hankel determinants of a fixed size \(n\) vanish identically in \(x\), meaning
\[
           \det(P_{j+i+k})_{0\le i,k<n}=0
                           \quad\text{for every }j\ge j_0>2p.         \tag{5}
\]
Then \(D\) is algebraic. It suffices for this that on those frames, for arbitrarily large \(R\) and some \(|x|=R\), at most \(n-1\) members of \(Y(x)\) have modulus above \(R^\delta\), counting multiplicity, where \(0<\delta<1/(1+b)\) and
\[
                 (n-1)/(1-b)+\delta < n/(1+b).                      \tag{6}
\]
A more flexible sufficient condition, useful at high order, is that at most \(K\) members are above \(R^\delta\), with
\[
                   K/(1-b)+(n-K)\delta < n/(1+b),\qquad K<n.         \tag{7}
\]
In this statement the frame is held fixed along its sequence. Existence of a frame-dependent sequence on a nonempty open set suffices.

## Proof

### Vertical traces and the inverse-radius product

The reflected expansion has the conjugated harmonic coefficients and \(Z_\ell(-kt)\) instead of \(Z_\ell(kt)\). The series converge normally on the punctured product by (1) and thus are the continuations, by identity from the real exterior. On pulling out the factors \(e^{\pm ikt}\), write the scattered parts times \(t\) as \(e^{\pm ikt} A_\pm(w,\omega)\), \(w=1/t\). The \(A_\pm\) are entire in \(w\), since each polynomial multiplier contains only nonnegative powers of \(w\) after combination with \(w^\ell\). With \(W=|\omega|\ge1\) one has
\[
       \log^+|A_\pm(w,\omega)|\le C(1+W^{g/(g+1)}+(W|w|)^g).           \tag{8}
\]
Indeed the absolute coefficient of degree \(i\) in the exponential-stripped \(Z_\ell\) is at most \(1/i!\). The homogeneous multiplier is bounded by \((|w|+e k/\ell)^\ell\), since \((\ell)_i\ge(\ell/e)^i\) from the geometric mean of the first \(i\) descending factors. Use (1), split the two powers with a loss of \(2^\ell\) and sum, using \(\sum_{\ell\ge1}(B/\ell^{1/s})^\ell\le C_s\exp(C_s B^s)\) for \(s>0\) by the geometric tail and the maximum term. This proves (8), including local normal convergence.

We claim the global bound \(|t|\le C W^b\) on \(D\). Use the fixed rotation annulus of the Appendix with central norm \(W\). Where \(|t|\ge W^b\), (8) and the two plane equalities give
\[
          k|\Im(t(d\cdot\omega-1))|+\log|t|\le C W^{1+b}.
\]
For \(|t|<W^b\) the imaginary part has that bound trivially. Thus one can use \(M_W=C W^{1+b}\) in the hyperbolic tangent argument there. The result follows at the centre of the annulus, and on bounded sets from the compact bound of the Appendix. In particular \(|y|\le C(1+|x|)^{1/(1-b)}\) for every frame on a compact family by applying this to \(|y|\ge1\).

For fixed \(\omega\), the zeros of \(1-w^2 A_+ A_-\) include all the inverse radii in \(D\), with at least their vertical multiplicities. This follows from local divisibility by the reduced equation of \(D\); the entire function is one at zero. Jensen's formula on radius \(2/r\) and (8) yield
\[
   \#\{|t|\ge r\}\le C(1+\log^+(1/r)+W^{g/(g+1)}+(W/r)^g).
\]
Integrating against \(l r^{l-1}dr\) up to \(C W^b\) gives
\[
                     \sum |t|^l\le C_l W^{b l+a}\qquad(l>g),         \tag{9}
\]
with locally uniform small-radius tails. For real \(s>g\) the absolute sums of order \(s\) are continuous, and so are the power sums at integral orders, by the tail and the local Weierstrass theorem on closed subannuli with no boundary roots at the direction under consideration.

Here are details ensuring that the power sums are holomorphic despite possible changes in the number of roots near zero. On any coordinate disk in the angular manifold with parameter \(\xi\), take \(c=1,i,\xi,i\xi\). For \(g<s<l,\ \eta>0\), the function
\[
               H=\pm\Re(c\,t^l)+\eta |t|^s
\]
is plurisubharmonic and strictly positive for sufficiently small \(|t|>0\) over compact subdisks. Cut it off by taking \(\max(H-\tau,0)\) inside a fixed small circle of such positivity and \(H-\tau\) outside, for \(\tau>0\) below the minimum on the circle. This is plurisubharmonic and zero near \(t=0\). Its trace over the fibres is subharmonic by local properness for the contributing clusters, summing along local branches with multiplicity and extending through collisions by continuity. This also holds if there are persistent multiplicities on the chosen disk by factoring the local Weierstrass polynomial over its meromorphic function field and using the generic multiplicities. As \(\tau\downarrow0\) the submean inequality passes to the limit by (9), or by monotone convergence with the bounded finite outer contributions. Then send \(\eta\downarrow0\). Both \(S_l\) and \(\xi S_l\) are harmonic on the disk and hence \(\partial_{\bar\xi} S_l=0\) by the Laplacian of the second function. This proves holomorphy in coordinates. The polynomial growth (9) gives degree at most \(\lfloor bl+a\rfloor\). For completeness, put \(D_0=\lfloor bl+a\rfloor+1\), so \(S_l=o(|\omega|^{D_0})\) at infinity. Split under \(\omega_3\mapsto-\omega_3\) as \(f(\omega')+\omega_3 g_0(\omega')\), \(\omega'=(\omega_1,\omega_2)\). Here the half sum and the half difference divided by \(\omega_3\) descend to entire functions. Away from the branch curve use either square root. At \(\omega_3=0\) the gradient in \(\omega'\) of \(1-(\omega')^2\) is nonzero. Take this as one base coordinate and a transverse parameter as the other. On the quadric they lift to \(\omega_3^2\) and the transverse parameter, so the even Taylor series in \(\omega_3\) and the odd series divided by \(\omega_3\) are convergent series in the two base coordinates. As \(|\omega|\le C(1+|\omega'|)\), Cauchy's estimate gives degree at most \(D_0-1\) for \(f\). On each line \(\omega'=s a'\) with \((a')^2\ne0\), \(|\omega_3|\asymp |s|\) at infinity, so \(g_0(s a')=o(|s|^{D_0-1})\). The homogeneous Taylor terms of \(g_0\) in degrees at least \(D_0-1\) vanish on that open set of directions, hence identically. This proves the asserted total degree. This proof of vertical holomorphy is the radial trace argument of the earlier critical angular order test.

Form the canonical product
\[
 B(w,\omega)=\prod_{t}\left[(1-wt)
            \exp\left(\sum_{s=1}^{p-1}(wt)^s/s\right)\right].
\]
It is holomorphic with the prescribed multiplicities of the inverse radii and has
\[
           \log^+|B(w,\omega)|\le C |w|^p W^{bp+a}.                  \tag{10}
\]
Indeed the elementary factor has log modulus bounded above by \(C |wt|^p\) by Taylor expansion near zero and directly outside. The convergence is locally uniform in the sense of finite clusters and small tails by (9). Near \(w=0\) the logarithm is the holomorphic series \(-\sum_{l\ge p}S_l w^l/l\). For joint holomorphy at arbitrary bounded \(w\), subtract the holomorphic traces of finitely many separated clusters from this series, leaving only radii so small that the remaining logarithm series converges uniformly on the desired \(w\)-disk. Multiply by the finite holomorphic factors from the clusters, using the symmetric functions of their roots. This also shows local equality of divisors, including where the fibre multiplicity exceeds one.

### Change of projection

Set \(B_x(y)=B(x/y,\omega(y))\). It is holomorphic for \(y\ne0\), including \(x=0\) where it is one. Its zeros are exactly \(Y(x)\) with multiplicity, so it cannot vanish identically by the modulus bound on \(y\). For \(0<r\le1\), (10) gives on \(|y|=r\)
\[
                   \log^+ |B_x(y)|\le C |x|^p r^{-2p},              \tag{11}
\]
since \(bp+a<p\) by \(p>g\). On \(|y|=T\ge1\) the bound is \(C|x|^p T^{bp+a-p}\), tending to zero. Jensen's circular mean
\(m_x(r)=\operatorname{avg}_{|y|=r}\log |B_x(y)|\)
is convex as a function of \(\log r\), with slope the winding number on zero-free circles and upward jumps at zeros by their multiplicities. The slope is zero beyond the last zero, since on a sufficiently large common circle we can deform \(x\) to zero using the uniform bound on \(y\)-roots. In fact \(m_x(r)=0\) there, by \(\log B_x\to0\) uniformly at infinity. For this last fact \(|x t/y|\) is uniformly small for every fibre root \(t\), by the angular modulus bound, and the Taylor estimate of the elementary factors together with (9) bounds the entire logarithm there by \(C |x|^p |y|^{bp+a-p}\). It follows that \(m_x(r)\ge0\) everywhere. Thus the mean absolute log is bounded by twice the mean positive part. Also the number of roots of modulus at least \(r\le1\) is at most \(m_x(r/2)/\log 2\). This proves absolute convergence in (2) and (3) by integration, with \(C_*=p\).

We justify the logarithmic differentiation at the missing end. On an outer circle traversed counterclockwise of sufficiently large radius \(T\) put
\[
             I=\frac1{2\pi i}\int_{|y|=T}y^j B_x'(y)/B_x(y)\,dy.
\]
For a zero-free inner circle \(|y|=r\) define \(I_r\) similarly, so \(I-I_r\) is the sum of \(y^j\) over the intervening roots. Consequently \(I_r\) has a limit at zero by absolute convergence. To compute it, take a smooth nonnegative density of integral one supported in \(1<\rho<2\), and average \(I_{\epsilon\rho}\) in \(\rho\) against this density. Use \(B'_x/B_x=2\partial_y\log|B_x|\), locally integrable even at the zeros. After passing to planar area measure the averaged integral is the pairing of this derivative with a smooth compactly supported function on the annulus, of size \(O(\epsilon^{j-1})\) and first derivative \(O(\epsilon^{j-2})\): the polar parametrization contributes \(y^{j+1}\) and the area conversion \(1/(\epsilon |y|)\). Integration by parts and (11) with the absolute-log estimate bound the average by \(C_x\epsilon^{j-2p}\), tending to zero. Hence \(I=\sum_{y\in Y(x)}y^j\). On the outer circle integrate by parts using the single-valued logarithm above and its convergent expansion in the \(S_l\). This gives exactly (2), with the coefficient \(l-j\) in that order. The Laurent support is in \([-h_l,h_l]\), proving both cutoffs and polynomiality.

### Extreme degrees

At a direction with a nonzero fibre, the meromorphic series
\(\sum_t t^p/(1-z t)\) has a pole at each reciprocal radius, since those residues add with equal sign at a fixed radius and the tails converge normally. Hence infinitely many \(S_l\) are nonzero. For the sequence realizing the limsup of \(h_l/l\), put \(j=l-h_l\), tending to infinity. The coefficient of \(x^l\) in (2) is nonzero as a function of the frame. Indeed the highest polynomial form of a minimal representative of \(S_l\) does not vanish identically on the null cone. Otherwise it would be divisible by the quadratic form, lowering the degree on \(\mathcal Q\). Evaluating that form at \(v\) gives the indicated extremal Laurent coefficient before the factor \(j/l\). Since \(l'-j\le h_{l'}\) for every contributing \(l'\), the limsup bound gives \(L_j/j\to 1/(1-\kappa)\).

Each monomial in the coefficient with \(l'=L_j\) uses at most \((h_{L_j}-L_j+j)/2\) factors of \(u\). Its degree in \(z\) is at most \(h_{L_j}-L_j+j=o(j)\). For a fixed \(j\) this is a polynomial family, with actual maximum degree \(d_j\). Its leading coefficient in \(z\) is independent of translations of the parameter, and the other choice of determinant changes it at most by a sign since \(V(-q)=V(q)\). Under \((v,u)\mapsto(c v,c^{-1}u)\) with \(c\ne0\), the coefficient of \(x^{L_j}\) in (2) scales by \(c^{L_j-j}\), with a corresponding nonzero rescaling of \(z\). Thus the exceptional set of projective directions is finite, by using rational local choices of \(q\) for the two affine projective charts. Off it the \(d_j\)-th derivative at a bounded \(z_0\) of \(P_j\) has modulus at least a constant times \(R^{L_j}\) for large \(R\), since all lower powers have uniformly bounded differentiated coefficients. Cauchy's estimate proves (4).

### Rank and algebraicity

Assume first the bound in (7), which includes (6) on setting \(K=n-1\). In the determinant in (5), multilinearity or the Vandermonde identity expresses it as the sum over unordered \(n\)-tuples of different indices of roots of the product of their \(j\)-th powers times the square of their Vandermonde. This identity passes from finite sums by absolute convergence. The Vandermonde costs at most \(C R^{n(n-1)/(1-b)}\) by the maximum root bound. There are at most \(K\) large entries. Summing the small entries by (3) and using the maximum bound on the large ones gives a bound
\[
       C_j R^{[K/(1-b)+(n-K)\delta]j+C_n}
\]
with \(C_n\) independent of \(j\). Each monomial in the determinant polynomial has degree at least \(n(j-a)/(1+b)\). For large \(j\), (7) implies that a nonzero determinant is impossible along even this sequence of moduli, since a nonzero polynomial has growth of its degree uniformly on large circles. This proves (5) on the open frame set and hence on all frames by polynomial identity. The frame variety is smooth irreducible, being isomorphic to the complex special orthogonal group in dimension three by completion using the cross product.

Work over the rational function field of the frames and \(x\), and let \(D_s(j)\) denote the shifted determinant of size \(s\), \(D_0=1\). Take the smallest positive size \(s\) with vanishing for all sufficiently large shifts. If \(s\ge2\), then the determinants of size \(s-1\) are eventually all nonzero, since
\[
       D_{s-1}(j+1)^2=D_{s-1}(j)D_{s-1}(j+2)-D_s(j)D_{s-2}(j+2)
\]
by the adjacent-minor identity, so any zero on the tail propagates forward. The last column of each size-\(s\) matrix on the tail is then a linear combination of the preceding columns with unique coefficients. Consecutive windows agree on the \(s-1\) common rows, where invertibility gives equality of these coefficients. Thus there is a single linear recurrence with constant-in-shift rational coefficients for the tail, also true for \(s=1\) with zero tail.

Clear denominators to give polynomial coefficients \(c_i(x,v,u)\), not all zero, \(0\le i<s\), with \(\sum_i c_i P_{j+i}=0\) at every parameter and every sufficiently large \(j\). For each fixed \(x\ne0\) and frame, the meromorphic series
\[
          \sum_{y\in Y(x)}
             \frac{y^{j_0'}\sum_i c_i y^i}{1-z y}
\]
for a sufficiently large fixed shift \(j_0'\) vanishes by all its Taylor coefficients. Its residues at \(1/y\) show that \(\sum_i c_i y^i=0\) for every actual root, including repeated ones. This is a nontrivial polynomial equation on the full parameter space of \(x,v,u,y\).

Finally the map
\[
           (x,v,u,y)\longmapsto (y/x, yv+u/y)
\]
is algebraic and onto the punctured product. No restriction of the free parameters was used in the residue argument. To see that the equation forces a proper algebraic constraint on the image divisor, on a dense Zariski open set of \(\omega\)'s choose a rational orthogonal transformation sending a fixed unit vector to \(\omega\), for example reflection in the plane normal to their difference when this difference has nonzero square. Then \(y v\) ranges exactly over \((\omega+i e)/2\) for unit vectors \(e\perp\omega\), a rational conic parametrized using the chosen transformation from a fixed perpendicular plane. The other summand is \((\omega-i e)/2\), and \(y\ne0\) is free with \(x=y/t\). In these coordinates the nontrivial equation becomes, after clearing denominators, a polynomial in the two free parameters with at least one coefficient nonzero as a regular function of \((t,\omega)\) on this open chart. All such coefficients vanish on \(D\) there. The projection of \(D\) contains an angular open set by local Weierstrass preparation, so the chart meets \(D\), and irreducibility extends the equation to all of \(D\). Thus \(D\) lies in a proper algebraic hypersurface and equals an irreducible component, by dimension and connectedness of the smooth locus of an irreducible complex algebraic variety. This proves the test.

## Appendix. The rotation estimate used in the proof
### Scope

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix an arbitrary real centre \(o\) and suppose the scattered wave of a measured column has single-valued Helmholtz continuation on \(\mathbb R^3\setminus\{o\}\). Use coordinates about \(o\) and the incident phase normalization there. On
\[
              (t,\omega)\in\mathbb C^*\times\mathcal Q,\qquad
                  \mathcal Q=\{\omega\in\mathbb C^3:\omega^2=1\},
\]
take the total germ and its real-space conjugate, continued from positive real radius \(t\) at spatial point \(t\omega\), with the conjugation performed before continuation. Squares are bilinear; norms are Hermitian. Let \(D\) be any irreducible complex hypersurface component of their common zero set. Such a component exists for a physical column, and any original realization has a nonempty open part of its lifted wall on one such component.

Uniformly over these hypersurfaces one has
\[
                    |t|=o(|\omega|)\qquad (|\omega|\to\infty),         \tag{1}
\]
with the radii also bounded over compact angular sets. This holds even at angular ends asymptotic to null directions perpendicular to \(d\). It only applies to the hypersurface part of the common set.


### Proof of the estimate


### Domain and elementary estimates

Translate and normalize so the plane is \(e^{ikd\cdot x}\). For every \(\epsilon>0\) the scattered germ admits a smooth source \(f_\epsilon\) supported in \(|x|<\epsilon\), by cutting the continued field off near zero and applying \(-\Delta-k^2\); the convolution with the outgoing fundamental solution agrees outside by uniqueness. On the lift in the statement the distance root for \(y\) in the support has the determination
\[
       r_y=t\left(1-2\omega\cdot y/t+y^2/t^2\right)^{1/2}
\]
by the expansion near 1 whenever \(|t|\ge C_0\epsilon|\omega|\) with sufficiently large absolute \(C_0\), using \(|\omega|\ge1\). Then \(|t/r_y|\le2\), \(|r_y-t|\le C_1\epsilon|\omega|\). The continued pair is
\[
           e^{\pm ikt\,d\cdot\omega}+ t^{-1} e^{\pm ikt} A_\pm,
                 \qquad |A_\pm|\le C_\epsilon e^{C_1 k\epsilon|\omega|},   \tag{3}
\]
by the Green formula for \(f_\epsilon,\bar f_\epsilon\) with opposite kernel signs. All the expressions agree on overlaps, by equality on the real end and holomorphic identity on the connected domains with strict radius inequality. Indeed the quadric is connected and paths in its base lift at sufficiently large radius; the radial fibres are exteriors of disks. Taking \(\epsilon\) arbitrarily small gives the full holomorphic continuation on the stated product.

Multiplication of the two zero equations gives \(|t|^2=|A_+ A_-|\) where (3) applies. This bounds all common radii over each compact set of directions. For any such direction the fibre in \(\mathbb C^*\) is discrete by holomorphy. The continued field agrees with each physical solution throughout its connected own exterior off the centre by continuation with one point removed. There are boundary points away from the centre with nonzero exterior normal derivative by Dirichlet data and Cauchy uniqueness (zero extension across a patch with vanishing derivative would solve the equation and vanish on an open set). Near such a point the complex field has smooth real and imaginary parts extended as real analytic functions to both sides; take a real linear combination with nonzero normal derivative. Its real analytic zero set contains the actual wall locally as an open patch by the implicit function theorem. Both total and conjugate therefore vanish on the complexification, by maximal total reality on that sheet. Lifting at positive real radius gives the asserted hypersurface and a patch in one irreducible component. Here we use the usual locally finite irreducible decomposition of complex analytic sets; a local full smooth sheet must belong to a component of the same dimension.

### A bounded angular annulus through every direction

For each \(\omega_*\) put \(W=|\omega_*|\). We claim that for \(W\) sufficiently large there is a complex rotation \(\omega(\xi)\) on a fixed closed annulus \(L^{-1}\le|\xi|\le L\), with \(\omega(1)=\omega_*\), satisfying
\[
       \sup|\omega(\xi)|\le C W,\qquad
       \min_{\text{two circles}} |d\cdot\omega(\xi)-1|\ge c W           \tag{4}
\]
with absolute constants. We give the construction allowing a complex rotation frame. Normalize \(\omega_*/W\). Its possible limit vectors as \(W\to\infty\) are Hermitian-unit null vectors \(v\). For each such \(v\), choose a real rotation axis \(e\) not parallel to \(d\) and with \(v\cdot e\ne0\). Rotate the components in the perpendicular plane through a complex angle with \(\xi=e^{i\phi}\). The angular scalar of the rotated \(v\) has form \(a\xi+b/\xi+c'\), where \(a,b\) are both nonzero. In fact the squared bilinear length of the transverse projection of \(v\) is \(-(v\cdot e)^2\ne0\), so both circular components are nonzero, as are those of the real transverse projection of \(d\). By compactness, finitely many axes suffice, with both moduli bounded below for the selected choice in a neighborhood of the entire compact set of limiting vectors. The normalized vectors for large W lie in this neighborhood. Taking one sufficiently large \(L\), the term \(a\xi\) dominates the bounded and inverse terms on the outer circle, and \(b/\xi\) dominates on the inner one, also after subtracting \(1/W\). This proves (4); the norm bound follows directly from the bounded rotation matrices on this annulus.

Now fix any point \((t_*,\omega_*)\) on a common hypersurface. Pull that hypersurface back to \((t,\xi)\) using the annulus above. Near each preimage point this is a zero set of a single holomorphic equation, not identically zero since the radial fibres are discrete. In particular no isolated point can result. Work on the closed annulus and write \(B(\xi)=d\cdot\omega(\xi)-1\). All radii at the preimage points are bounded for this fixed \(W\). By (3), applied at the two signs separately, there are constants independent of \(\epsilon,W\) in the first term of
\[
                 |\Im(k t B(\xi))|\le C_2\epsilon W^2+C_\epsilon' W
                                      =:M_W .                         \tag{5}
\]
Indeed for \(|t|\ge\max(1,C_0\epsilon |\omega|)\) use the two upper bounds in (3) after removing \(e^{\pm ikt}\). Otherwise use \(|B|\le C W\) and the trivial modulus bound. Increase the constants to make \(M_W\ge1\).

On the preimage curve use the holomorphic function
\[
            \frac1{B(\xi)}
                     \tanh\left(\frac{\pi k t B(\xi)}{8M_W}\right),
\]
removing the singularity at \(B=0\). By (5) it has no poles there and the hyperbolic tangent has modulus at most one. Its maximum is at most \(1/(cW)\) by (4). Indeed use the maximum principle on local curve branches: on approach to \(t=0\) the function tends uniformly to zero for this fixed annulus, and there are no other escape points away from the two boundary circles. An excess interior maximum can also be excluded by a small strictly subharmonic perturbation of the squared modulus by \(|t|^2+|\xi|^2\), on a compact truncated preimage. The equation is defined in a neighborhood of every point with \(t\ne0\), including over both circles.

For points where \(|B|\le cW/2\), inversion of \(\tanh\) on the strip \(|\Im z|\le\pi/8\) now gives \(|t|\le C M_W/W\), increasing constants for the fixed \(k\): use \(|\operatorname{artanh} z|\le2|z|\) for \(|z|\le1/2\), or the value at the removable point. To ensure this at the starting point we may and do take \(L\) still larger in (4) so that the lower bound \(c\) exceeds 4; the leading terms there grow linearly in \(L\), and \(|B(1)|\le W+1\). This \(L\) stays fixed independently of \(\epsilon,W\). Thus \(|t_*|\le C\epsilon W+C_\epsilon''\). Sending first W and then the inverse source radius to infinity proves (1).


