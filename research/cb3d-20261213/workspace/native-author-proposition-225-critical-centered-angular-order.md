# Proposition 225. The critical angular order characterizes the same sphere even at infinite quadratic-factorial type

## statement

In Proposition 224, the condition \(L_c<\infty\) can be weakened to the following: for every \(0<\epsilon<1\), there are finite \(M_\epsilon,B_\epsilon\) for which
\[
              \|f_\ell\|_\infty\le
            M_\epsilon B_\epsilon^\ell/(\ell!)^{2-\epsilon}.
\]
Any original realizer is still a ball centered at \(c\), and in particular its actual \(L_c\) is finite. This conclusion concerns the single recorded column.

## proof

We use a trace estimate on the actual simultaneous zero curves of Proposition 224. Fix one null ruling with \(d\cdot n(t)-1=\alpha t,\ \alpha\ne0\). Temporarily assume the above harmonic bound with just the one factorial exponent \(1+s,\ 0<s<1\). Write \(\rho=1/s,\ \delta=(1-s)/(1+s),\ T=1+|t|\). The finite Hankel sum in (224.1), with the altered factorial exponent, now gives
\[
 \log^+|A_\pm(w,n(t))|\le C(1+T^{1/(1+s)}+(T|w|)^\rho).
\]
Indeed the same split of \((1+\ell |w|/k)^\ell\) reduces the sum to two exponential series with coefficients \(C^\ell/(\ell!)^{1+s}\) and \(C^\ell/(\ell!)^s\), respectively. The bound \(\sum_{\ell\ge0} x^\ell/(\ell!)^a\le C_a\exp(C_a x^{1/a})\), \(a>0,\ x\ge0\), follows by splitting at a fixed multiple of \(x^{1/a}\), using \(\ell!\ge(\ell/e)^\ell\) and a geometric tail.

Let \(Y\) be a closed irreducible nonvertical curve of simultaneous roots in \(\mathbb C_t\times\mathbb C^*_r\). On \(|t|\le T_0,\ T_0\ge2\), \(g=\alpha t r\) misses the imaginary rays of modulus at least \(K T_0^{1+\delta}\) for some fixed \(K\). Indeed a root there has \(|r|\ge K T_0^\delta/|\alpha|\), and its separate exponential identities require \(k|\Im g|+\log|r|\le C[1+T_0^{1/(1+s)}+(T_0/|r|)^\rho]\). Use \(\rho(1-\delta)=1+\delta=2/(1+s)\) and increase \(K\). The slit-map maximum principle of Proposition 224 now gives
\(\left|\Phi(g/(K T_0^{1+\delta}))\right|\le |t|/T_0\) on the curve over this disk. Taking \(T_0=\max(2,2|t|)\), and using \(|\Phi^{-1}(z)|\le C|z|\) for \(|z|\le1/2\), gives \(|r|\le C T^\delta\) throughout \(Y\), including \(t=0\) by continuity. The argument still permits infinitely many sheets escaping to \(r=0\).

In a fiber of \(Y\) count the nonzero radii \(r_j(t)\) with vertical intersection multiplicity. Put
\(D(t,w)=w^2 A_+(w,n(t))A_-(w,n(t))-1\).
This function is entire, equals \(-1\) at \(w=0\), and its zeros at \(w=1/r\) include those of the reduced curve \(Y\) with at least their fiber multiplicities. The last fact follows from local factorization since \(D\) vanishes on the whole curve and no vertical fiber is a component of \(D=0\). Apply Jensen's formula to \(D(t,\cdot)\) on the disk of radius \(2/u\) and count zeros in the disk of radius \(1/u\). It gives
\[
 \#\{j:|r_j(t)|\ge u\}
 \le C[1+\log^+(1/u)+T^{1/(1+s)}+(T/u)^\rho].
\]
For \(p>\rho\), integrating this inequality against \(p u^{p-1}du\) up to \(C T^\delta\) gives
\[
                  \sum_j |r_j(t)|^p\le C_p T^{\delta p+2/(1+s)} .
\]
In particular the tails from \(|r_j|\le u\) tend to zero uniformly on compact \(t\)-sets.

For an integer \(p>\rho\) the trace \(S_p(t)=\sum_j r_j(t)^p\) is holomorphic despite the missing radial end. We give details independent of any valence bound. All such power traces and absolute traces with real exponent \(p>\rho\) are continuous by the uniform tails and finite branched projection in a compact radial annulus with boundary avoiding the reference fiber. Fix a relatively compact base disk, choose \(\rho<p'<p\), and put \(a(t)=1,i,t\) or \(it\). For \(\eta>0\),
\[
 H_\eta(t,r)=\Re(a(t)r^p)+\eta |r|^{p'}
\]
is plurisubharmonic, and is positive on \(0<|r|\le r_0\) for a sufficiently small \(r_0\) uniform on the disk. The same is true with the opposite sign before the real part. For a positive \(b\) smaller than the minimum on \(|r|=r_0\), use \(\max(H_\eta-b,0)\) inside that circle and \(H_\eta-b\) outside. The two formulas agree near the circle, give a plurisubharmonic function, and are zero at all sufficiently small radii. Its fiber trace is locally a finite sum over proper local branched sheets and is subharmonic: off ramification sum the branch submean inequalities; at the isolated branch values use continuity and removability for a locally bounded subharmonic function. The discarded sheets near zero contribute identically zero for this cutoff. As \(b\downarrow0\) the trace increases to the continuous fiber trace of \(H_\eta\), and the submean inequality passes to the limit by the local absolute bounds. Let \(\eta\downarrow0\). Both signs give harmonicity of \(\Re(a(t)S_p(t))\). In particular \(S_p\) and \(tS_p\) have harmonic real and imaginary parts. The distributional identity \(\Delta(tS_p)=t\Delta S_p+4\partial_{\bar t}S_p\) now proves holomorphy. Cauchy's estimates yield
\[
                    \deg S_p\le\lfloor\delta p+2/(1+s)\rfloor .
\]
Here and below the zero trace is allowed.

Apply this estimate to the same curve and radii for all \(s<1\) sufficiently close to one. For each fixed integer \(p\ge2\) we may arrange \(p>1/s\) and \(\delta p+2/(1+s)<2\), so every \(S_p\) is affine in \(t\). The meromorphic function
\[
                       G_t(z)=\sum_j \frac{r_j(t)^2}{1-z r_j(t)}
\]
has locally normally convergent small-radius tails. Every \(1/r_j(t)\) is an actual pole, since equal roots contribute residue \(-m r_j(t)\ne0\) with positive integral multiplicity \(m\). Its Taylor series at zero has coefficients \(S_2(t),S_3(t),\ldots\). Affinity gives \(G_t=(1-t)G_0+tG_1\), first near zero and then everywhere meromorphically. Hence the radius at every point of \(Y\) lies in the union of the two countable fiber spectra over \(0,1\). By the open mapping theorem it is constant on the irreducible curve. The two-ruling argument, the real-wall density argument, and the centered spherical multipoles in Proposition 224 now identify the whole ball and its radius.

For a fixed exponent \(1+s<2\) the degree bound grows with \(p\); affine interpolation of every trace does not follow. A general compact wall with its genuine plane conormal provides a single-factorial bound from its surface source. The proof makes no inference that two equal columns improve that bound.
