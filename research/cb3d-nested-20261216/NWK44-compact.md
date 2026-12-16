# NWK44-2. Exact return kernel and a countertest with two genuine independent Helmholtz phases

Use the notation of N116, N117, NWK44-1. The following transform uses **every** real interval $[z_0-L,z_0+L]\subset\mathcal I$. It includes both extreme characteristic values of a compact Wick return if we take the smallest such enclosing interval.

## 1. Compact regular kernel

For $-1\le \mu,\nu\le1$ put
\[
              z=z_0+L\mu\nu,\qquad
              H=L\sqrt{(1-\mu^2)(1-\nu^2)}.
\]
The function $K(\mu,\nu)=V(H,z)$ is real analytic on the whole closed square, including the loci where the coordinate change is singular. Indeed $V$ is even regular on the real axis and $z\pm H$ are in the chosen interval by the cosine addition formula. In the open square it satisfies
\[
                 (T_{c,\mu}-T_{c,\nu})K=0,\qquad c=kL.
\]
For example use $H_\mu=-H\mu/(1-\mu^2)$, $z_\mu=L\nu$ and exchange the variables. On subtraction the cross term cancels and the remaining expression is
$L^2(\mu^2-\nu^2)(-V_{HH}-V_H/H+V_{zz}+k^2 V)$.
This is the actual radial equation, including its first derivative. At $\nu=1$, $K(\mu,1)=g(\mu)$.

For each fixed $n$ project in $\mu$ on $S_n$. Integration by parts now gives a regular solution of the same Sturm equation in $\nu$ with boundary value $b_n$. It must equal $b_n S_n(\nu)/S_n(1)$. Consequently
\[
       K(\mu,\nu)=\sum_{n=0}^\infty
                        b_n\,\frac{S_n(\mu)S_n(\nu)}{S_n(1)}.         \tag{1}
\]
Convergence holds uniformly on the real square by the exponential coefficient bound and the polynomial bounds in NWK44-1 §2. The other entry has the conjugate coefficients. No single phase has been imposed on either analytic continuation.

## 2. Horizontal return test

If $K(t_*,\nu)=0$ on any open interval of $\nu$ for $0<|t_*|<1$, it vanishes on that whole row. Hence $b_n S_n(t_*)=0$ for every $n$. The possible surviving indices have zero density. Here are details including exceptional rational angles.

Write $\theta=\arccos t_*\ne\pi/2$, $N=n+1/2$. The bounded perturbation gives
\[
                    \lambda_n=n(n+1)+c^2/2+O_c(1/n).
\]
Indeed project the equation onto the orthogonal complement of the $n$th normalized Legendre polynomial. The gap for $T_0$ is of order $n$, so the component there has norm $O_c(1/n)$. The remaining projection gives the eigenvalue shift $c^2\langle t^2P_n,P_n\rangle+O_c(1/n)$ with $P_n$ normalized. The Legendre recurrence gives the mean $1/2+O(1/n)$. For $u=\sqrt{\sin\theta}S_n(\cos\theta)$ this yields
\[
            u''+(N^2+q_n)u=0,\qquad
 q_n=-\tfrac{c^2}{2}\cos(2\theta)+\tfrac1{4\sin^2\theta}+O_c(1/n)
\]
on the compact interval from $\pi/2$ to $\theta$. Rescale $u$ by a nonzero constant to agree in both initial data at $\pi/2$ with $\cos\varphi$, $\varphi=N\theta-\pi/4$. This is possible by parity. The elementary Volterra sine kernel gives
\[
  u(\theta)=\cos\varphi
       -\frac{\sin\varphi}{2N}
               \left(-\frac{c^2}4\sin 2\theta-\frac14\cot\theta\right)
           +O_{c,\theta}(N^{-2}).                                   \tag{2}
\]
In detail the first integral is $-N^{-1}\int_{\pi/2}^{\theta}
\sin(N(\theta-r))q_n(r)\cos(Nr-\pi/4)dr$. Its nonoscillatory part is the displayed correction. The other part costs $O(N^{-2})$ by integration by parts. The second and higher iterates together cost $O(N^{-2})$ by the bounded kernel on the compact interval.

If $\theta/\pi$ is rational, there are finitely many leading phases modulo $2\pi$, and the coefficient in parentheses is nonzero since $\theta\ne\pi/2$. Thus no sufficiently high index vanishes there. If $\theta/\pi$ is irrational, the indices where $\cos\varphi=O(1/n)$ have gaps tending to infinity, since a fixed nonzero difference recurring along such a sequence would give an integer multiple of $\pi$ for that difference times $\theta$. This proves the density assertion. It is incompatible with (2) of NWK44-1.

In Wick variables the test is a compact return with
\[
           \frac{(z-z_0)^2}{L^2 t_*^2}
                 +\frac{H^2}{L^2(1-t_*^2)}=1,\qquad H\ge0.           \tag{3}
\]
Thus sparsity forced by even an open horizontal germ is incompatible with the genuine outgoing axial pair on this interval. No reference obstacle is being prescribed. The argument diagnoses what changes between the true end and the following exact two-phase countertest. In particular an assumed return in the general problem need not be horizontal.

## 3. Two independent analytic phases with exactly the same compact return

For some $c>0$ the regular spheroidal functions $S_3,S_6$ have a common zero $t_*\in(0,1)$. We give the argument since the scalar example in N117 would not test two-phase dependence.

Normalize $S_6(0)<0$ and $S_3'(0)>0$. The positive zero of $S_3$ is unique and continuous in $c\ge0$. Use simplicity and compact perturbation continuity, regular ODE dependence and parity. Interior zeros are simple and the regular endpoint value cannot vanish. For local constancy of the count up to an endpoint one may use the twice-integrated endpoint estimate of NWK44-1 §2 uniformly on a compact parameter interval. At zero parameter this is the usual Legendre count. The third Legendre root is $t_3=\sqrt{3/5}$, and the sixth Legendre polynomial $(231t^6-315t^4+105t^2-5)/16$ is negative there.

For $c\to\infty$ rescale $r=\sqrt c\,t$ and use unit $L^2(dr)$ normalization. The operator divided by $c$ has form
\[
            \int_{-\sqrt c}^{\sqrt c}
                  \left[(1-r^2/c)|u'|^2+r^2|u|^2\right]dr .
\]
Its first seven eigenfunctions converge on compact sets in $C^1$ to the corresponding normalized harmonic oscillator eigenfunctions, with the indicated signs at zero. For completeness, compactly supported smooth cutoffs of the first oscillator modes give by min-max each upper eigenvalue limit at most $2n+1$. Unit norm and these bounds give a common $O(R^{-2})$ tail mass outside $[-R,R]$ and uniform local $H^1$ bounds. The differential equation gives locally bounded $H^2$ norms and compactness in $C^1$ on smaller intervals. Every subsequence therefore has a further subsequence giving orthonormal limit functions on the line that solve the oscillator equation, by the tail bound. Its consecutive eigenvalues $2n+1$ with Hermite modes follow from the raising and lowering factors $\mp\partial_r+r$ and the Gaussian ground state. Orthogonality and the upper limits force each of these first seven limits in order. Simplicity and the sign conventions then give the asserted convergence.

The positive third-mode zero on this scale tends to $\sqrt{3/2}$ by the simple root of $8r^3-12r$. The sixth mode has Hermite polynomial
$64r^6-480r^4+720r^2-120$, negative at zero but positive at $\sqrt{3/2}$ (value $96$). Thus the sixth function at the positive third zero changes sign as $c$ varies. Some finite $c_*>0$ gives the claimed common zero.

Fix the prescribed $k>0$, take $L=c_*/k$, and form the real axisymmetric entire Helmholtz solutions
\[
 B_n(\rho,z)=i^{-n}
       \int_{-1}^1 S_n(t;c_*)\, e^{ik(z-z_0)t}
                              J_0(k\rho\sqrt{1-t^2})\,dt,\qquad n=3,6 .
\]
The axis trace is a nonzero real multiple of $S_n((z-z_0)/L;c_*)$. Indeed $T_{c_*,u}e^{ic_*ut}=T_{c_*,t}e^{ic_*ut}$, so integration by parts gives a regular solution of that equation in $u$. Fourier injectivity gives nontriviality and parity gives reality. Thus (1) gives the same compact arc (3) for **both** $B_3,B_6$ on imaginary radius. Their axis traces are independent. Their ordered pressure pair is not confined to a fixed projective value on any open noncharacteristic piece by Cauchy uniqueness. The axis zeros at the two endpoints are simple for each. There is a genuine analytic real-radius zero germ by $H^2=-\rho^2$ at both poles. This tests folds, both end germs and independent quadratures, even for the exact weighted equation.

The pair is a smooth Herglotz illumination without the prescribed incident atom, and the real continuation of (3) itself is noncompact. It gives no legitimate nested scatterers. Nor is it the R998 mixed example, which has a fixed atom and a nonzero scattered field. The point is that mere independence of two regular phases, even globally entire ones, cannot discard a compact return. The obstruction in §2 came from record density on the actual scattering access.
