# Displacing the sites as well as varying the complex masses

## Lemma. A logarithmic coefficient that persists in the non-spherical chart

### Statement

Set $k=1$. On any sufficiently smooth-close perturbation of the sphere of radius 8, at every site $s$, the off-diagonal kernel $R(y,s)=\Re\Lambda_K^+(y,s)$ has a **nonzero** coefficient $b(s)$ of $\log r$ at degree zero, where $r$ is local coordinate distance to $s$. In orthonormal coordinates at a fixed site its leading singularity is $1/(2\pi r^3)$. If $P,S$ are real analytic near $s$, $v$ is a fixed nonzero real tangential vector at $s$ and
\[
        P(y)\partial_{s,v} R(y,s)+S(y)R(y,s)
\]
extends smoothly across $s$, then both analytic germs vanish.

### Proof

Here are details of the symbol input and the derivative precision needed. We use the standard classical pseudodifferential calculus on a smooth compact surface without boundary: products have the asymptotic symbol obtained by summing $\partial_\xi^\alpha p\, D_x^\alpha q/\alpha!$ for left symbols ($D_x=\partial_x/i$), and a scalar elliptic classical symbol admits a parametrix modulo smooth kernels by successively inverting its leading homogeneous term and cancelling lower homogeneous terms. These are the composition and elliptic parametrix theorems of the classical calculus (Hörmander, *The Analysis of Linear Partial Differential Operators III*, Ch. XVIII). For the kernel expansion see also Ponge, arXiv:0710.5783, (1.4)–(1.5). We give the local justification for its use and for continuous dependence here.

For the outward-from-material normal, exterior Green representation gives $S_0\Lambda_K^+=-I/2+D_0$ on the wall, where $S_0$ is the free outgoing single-layer trace and $D_0$ the integral part of the free double-layer trace. Both are classical of order at most $-1$ in dimension two on the surface. In local coordinates expand $e^{i|x-y|}/(4\pi|x-y|)$ and its conormal derivative times the surface Jacobian about the diagonal, with $x,y$ now embedded points. The normal numerator in the double layer vanishes to second order. Thus both expansions start at degree $-1$ and proceed in integral degrees with smooth angular coefficients and conormal remainders (each difference-variable derivative costs one power). Fourier transformation of each homogeneous kernel away from frequency zero gives the corresponding homogeneous symbol; smooth polynomial terms give no homogeneous term away from zero. This follows by extending homogeneously as locally integrable tempered distributions and cutting off near the diagonal, integrating by parts on the discarded part at high frequency. The remainders satisfy the symbol estimates by splitting into dyadic annuli: degree $j$ with cutoff at distance $t$ contributes $O(t^{2+j+|\alpha|}(1+t|\xi|)^{-N})$ after $\alpha$ frequency derivatives for any fixed $N$, also after base derivatives. The leading symbol of $S_0$ is $1/(2|\xi|_g)$ by the two-dimensional Newton kernel transform. Hence the exterior normal operator is classical of order one even if $S_0$ is not globally invertible. A smoothing parametrix error composed with $\Lambda_K^+$ is smoothing by the same Sobolev regularity for the opposite radiation adjoint. Every fixed homogeneous term depends continuously on finitely many embedding jets.

Use right symbols, i.e. base variable $s$, equivalently transpose the calculus. The terms of orders $1,0,-1$ give off-diagonal homogeneous degrees $-3,-2,-1$. The term of order $-2$ gives a smooth angular term of degree zero plus a scalar multiple of $\log r$, depending continuously on the jets. Indeed extend the homogeneous symbol across zero by subtracting the constant test value near frequency zero. Under scaling the defect is a multiple of the delta distribution with coefficient given by the spherical integral of the symbol times the logarithmic scale factor. Inverse Fourier transform gives the assertion. Low-frequency modifications are smooth. The order $-3$ remainder has bounded kernel, with first derivative $O(1+|\log r|)$ by summing dyadic frequency bounds $C 2^{-j}(1+2^j r)^{-N}$ with a factor at most $2^j$ for a derivative. Including the area density in the right symbol preserves these statements. Thus along each ray the differentiated kernel through degree $-1$ has powers starting at $-4$, with no logarithms through degree $-1$. Its leading term is $3(v\cdot\theta)/(2\pi r^4)$, $\theta=(y-s)/r$. These assertions apply to its real part too.

To identify the log coefficient on a sphere of radius $R_0$ use the outgoing spherical Hankel function $H_l$. With $u$ the scalar product of unit directions, the zonal series has terms
\[
 \frac{2l+1}{4\pi R_0^2}P_l(u)
 \left[-\frac{l+1}{R_0}+\Re\frac{H_{l-1}(R_0)}{H_l(R_0)}\right]
\]
for $l\ge1$, with the omitted zeroth term smooth. For fixed $R_0$ the ratio is $O(1/l)$ by large-order Bessel asymptotics, and the three-term recurrence gives $R_0/(2l-1)+O(l^{-3})$ (NIST DLMF 10.19, 10.47 and 10.51). The first part is the exterior Laplace normal kernel. Off the diagonal it is $1/(2\pi |y-s|^3)$ with chord distance, by the sphere Poisson kernel. The remaining zonal coefficient is $(1+1/l+O(l^{-2}))/(4\pi R_0)$. The last error gives a bounded continuous function. The generating series of the $P_l$ is $(1-2ut+t^2)^{-1/2}$. Its Abel value at 1 gives only an inverse chord power. The sum with factor $1/l$ gives
\[
 \int_0^1 ((1-2ut+t^2)^{-1/2}-1)\,dt/t
            =-\log\sqrt{2-2u}+O(1).
\]
For the last estimate one can integrate $((1-t)^2+2(1-u))^{-1/2}$ on $[1/2,1]$ instead, with a uniformly bounded integral error. The Abel identities identify the kernels by distributional convergence and local uniform convergence away from the diagonal. Thus $b=-1/(4\pi R_0)$, independent of tangential coordinates and nonzero. Smooth changes of the chord or local distance in the negative homogeneous powers create no logarithm. Continuity of this coefficient proves the assertion throughout a sufficiently small housing neighborhood.

Suppose $P$ has first nonzero homogeneous term $P_n$ of degree $n$. No term of $S$ of degree less than $n-1$ is possible: its first such term times $r^{-3}$ is either unbounded or of parity opposite a smooth Taylor term of that degree after multiplication. The coefficient of degree $n-4$ in the product sum must itself vanish, by the same parity (or negative degree). Hence on the unit circle
\[
              3(v\cdot\theta)P_n(\theta)+S_{n-1}(\theta)=0
\]
with a missing term interpreted as zero. For $n=0$ this is impossible. For $n\ge1$, the coefficient of $r^{n-1}\log r$ is exactly $b(s) S_{n-1}(\theta)$. The derivative of the log only gives a power of degree $-1$, and logarithms multiplied by $P$ first occur at degree at least $n$. The bounded remainders above suffice after subtracting the lower powers along each ray. Smoothness forces that logarithmic coefficient to vanish, contradicting the last display. Thus $P$ is identically zero near $s$ and the leading parity argument forces $S=0$ there as well. Merely retaining the curvature correction of order $r^{-2}$ would not justify this step.

## Lemma. Additional tangential columns

### Statement

In (W) impose $c_j\ne0$ at every site and allow also
\[
              \sum_j c_j\,\partial_{s_j,p_j} P_j
\]
in $f$, where $P_j=\mathcal P_K^+\delta_{s_j}$ on the tube and $p_j$ is an arbitrary **real** tangential vector. Then for a residual choice of the housing in the same sufficiently small analytic chart, (W) holds with the extra $\sum |p_j|^2$ under the square root. The lower bound is uniform on compact sets avoiding vanishing $c_j$ and site collisions. Call this estimate (J).

### Proof

When all $p_j=0$ use (W). Otherwise vary the housing away from all sites and the web supports as before. The extra terms in $f$ are source derivatives of the separated Green conormal. The derivative rule for $f$ is unchanged on this free patch: the site and its tangent coordinates remain fixed during this variation, and one differentiates the separated Green formula in the site variable. In the row identity in the proof of (W), at any site with $p_j\ne0$ the additional singularity in $q_f$ is $c_j\partial_{s_j,p_j}R(y,s_j)$ plus a smooth function. With $P=\Re(c_j\Phi)$ and $S=\Re(z_j\Phi+c_j[\Psi+\Lambda_K^+(v\Phi)])$, both analytic near that site, the preceding lemma gives $P=0$ there. Continuation gives $P=0$ everywhere. As in (W) this contradicts finite rank because $\Im(\mu c_j)$ is not identically zero. The same slice proof with two extra real coordinates per site, using finitely many site charts per compact set, gives (J). All parameter derivatives required here exist by differentiating the separated smooth kernels a finite number of times. The chart may include the same additional finite spherical-polynomial displacements of the housing.
