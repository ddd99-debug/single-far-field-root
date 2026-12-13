# Automatic algebraicity at a puncture of finite growth order above one

## Statement

Use the hypotheses of the integer growth theorem included below, with its notation for the physical total, centred harmonic coefficients, and one reduced irreducible simultaneous hypersurface component \(D\). For the one prescribed plane suppose that the scattered germ extends as a single-valued Helmholtz solution throughout real space except possibly at the chosen centre, and that the null growth order \(\gamma\) of the included theorem satisfies \(1<\gamma<\infty\).

Then \(D\) is algebraic in the punctured radial product. In particular any original physical realization has a relatively open nonempty wall patch on the smooth real locus of an irreducible complex polynomial surface defined over the reals. The argument requires no hypothesis on the count of complex radii, rotational symmetry or topology beyond the physical setting.

## Proof

The two included results below are used in full, including estimates in their proofs. We number their equations by their own local labels. We will compare the power sums at changing frames with a holomorphic phase. The issue is that the small-root bound for an arbitrary complementary spinor in (F) of the integer growth proof is much too large for the determinant argument. The last part of this proof improves it without changing the frame.

### Leading coefficients and the choice of point

By the integer growth proof, \(\gamma\) is an integer, \(L(R)=O(R^\gamma)\) and (1) of the transform holds with \(g=\gamma\). Write \(m=(\gamma-1)/2\), possibly a half integer, and \(b=(\gamma-1)/(\gamma+1)\). Use \(p\) sufficiently large as in the included transform and a single \(\delta=1/10\). Keep the sequence of maximizing points of the integer growth proof, including its choice of \(w_0,u_0\), the shrinking spinor disk, \(v=v_s=V(w_s)\), \(u=u_0/(2v\cdot u_0)\), \(|x|=R\) and the attained logarithm \(L\). Thus \(L/R^\gamma\) has a strictly positive finite limit along a subsequence. Pass also to limits \(w_s\to w_*,\ x/R\to\xi\), with \(w_*\) a positive multiple of \(w_0\). Denote the limiting frame by \(v_*,u_*\). There is a fixed number \(K\ge1\) of large roots for these ordinary frames after passage to a subsequence, and
\[
           \frac{ik(d\cdot v)y^2}{x L}\to1
\]
for each. For all sufficiently large \(j\) let
\[
           C_j(v,u)=[X^{(\gamma+1)j}]P_{2j}(X;v,u).
\]
These coefficients are nonzero polynomials on the frame variety. By (J) of the included proof,
\[
           C_j(v_*,u_*)=K\lambda_*^j,\qquad
            \lambda_*=\lim\frac{L}{ik(d\cdot v)x^\gamma}\ne0 .        \tag{1}
\]

We make the generic choice in that proof with the following additional countable exclusions, specified before the selection. Avoid the vanishing of every nonidentically zero polynomial of either of these types:
* leading coefficients in \(X\) of every nonzero shifted Hankel determinant as in (5) of the transform, in every size and shift;
* the polynomials testing \(C_j=K(C_{h+1}/C_h)^j\) after clearing denominators, for all positive integer \(K\) and all available large \(j,h\).
Here the exponent \(\gamma\) in the coefficient definitions is fixed by the data, independently of the sequence. Equivalently one can list all integer exponents. The exclusions persist when passing to the indicated limiting frame: under \(v\mapsto c v,\ u\mapsto u/c\), the coefficient of \(X^l\) in \(P_j\) scales by \(c^{l-j}\) by the transform. Thus \(C_j\) scales by \(c^{(\gamma-1)j}\); in a determinant every product contributing to a fixed power has the same scaling, since the sum of the row and column indices is fixed. The two types are therefore homogeneous under this change. Such a selection of the limiting frame is possible by the countable-exclusion argument in the integer growth proof. In (1) fix a sufficiently large \(h\) and put
\[
        \lambda(v,u)=C_{h+1}(v,u)/C_h(v,u).
\]
We now have the identities \(C_j=K\lambda^j\) for all sufficiently large \(j\) as rational functions, not just at the limiting frame, since any nonidentity would have been excluded at that frame.

In the rest of the proof for spinors \(w\) near \(w_*\) take \(v=V(w),\ u=u_0/(2v\cdot u_0)\), both holomorphic in \(w\). Use a local bounded holomorphic lift \(u=V(q)\) obtained by scaling the fixed spinor of \(u_0\). Write \(\lambda(w)=\lambda(v,u)\); it has no zeros or poles in a fixed small closed neighborhood and scales by \(c^{2(\gamma-1)}\) under \(w\mapsto c w\). In this neighborhood
\[
      \frac{P_{2j}(X;v,u)}{X^{(\gamma+1)j}}
                      = K\lambda(w)^j+O_j(R^{-1})                    \tag{2}
\]
uniformly when \(|X|\asymp R\) for every fixed large \(j\). With
\(\phi(w,X)=ik(d\cdot v)\lambda(w) X^\gamma\),
one has \(\Re\phi(w,x)\ge c R^\gamma\) on a sufficiently small such neighborhood for some fixed \(c>0\) by (1).

### Recovering the exponent from high moments

Call a sequence of evaluation points \(w,X\) in this compact chart with \(|X|\asymp R\) admissible for the following calculation if \(|A(v,X)|\ge e^{c'R^\gamma}\) for a fixed \(c'>0\), and
\[
      S(X,y)=A(v,X)(1+o(1))\quad
        (R^{\gamma/2+\delta}\le |y|\le C R^{(\gamma+1)/2})            \tag{3}
\]
uniformly. Here \(S\) is the scattered sum used in (E) of the integer growth proof with this ordinary \(u\). The constant \(C\) is taken large enough to include every root, possible by the transform's bound \(|y|=O((1+|X|)^{1/(1-b)})\). The original maximizing sequence is admissible by (F).

At such points put \(a_i=y_i^2/X^{\gamma+1}\) for the roots above this cutoff. These are bounded and lie asymptotically on a line avoiding zero:
\[
   \Re\{ik(d\cdot v)(X/R)^\gamma a_i\}
                   =R^{-\gamma}\log |A(v,X)|+o(1)\ \ge c'+o(1).     \tag{4}
\]
This follows by taking absolute values in (E). For any fixed large \(j\) the remaining roots contribute at most \(C_j'R^{p-(1-2\delta)j}\) to the normalized sum (2), by (3) of the transform.

It follows that eventually there are exactly \(K\) large roots and \(\max_i|a_i-\lambda(w)|\to0\). Here are details. Pass to converging subsequences of the chart coordinates, \(X/R\), and the logarithm in (4) after scaling, bounded by finite type. If the number tends to infinity, normalize the counting measures to probabilities, supported in a common compact disk. A weak limit is supported on the limiting line, away from zero, with all high moments zero by (2) and the small-root bound. Polynomial approximation on a segment as in the integer growth proof excludes that. If the number is bounded, pass to a fixed count and limits of all the large roots in the \(a_i\) coordinate. By (2) the sums of powers on the resulting finite multiset equal \(K\lambda_{\rm lim}^j\) for all sufficiently large \(j\), where \(\lambda_{\rm lim}\ne0\) is the corresponding limit. The Vandermonde determinant on distinct nonzero points forces equality of the multisets. This also excludes an empty group.

We need the sum of these roots in the \(a_i\) coordinate more accurately. For a fixed sufficiently large \(J\), the vector of sums of powers \(J,\ldots,J+K-1\) on \(K\) variables gives local holomorphic coordinates in their elementary symmetric functions at the repeated tuple \((\lambda,\ldots,\lambda)\), \(\lambda\ne0\). Indeed its Jacobian with respect to the variables is a nonzero constant times the Vandermonde times \(\prod a_i^{J-1}\); divide by the elementary-symmetric Jacobian and extend the resulting polynomial identity across collisions. Use the inverse function theorem uniformly near the limiting tuple after shrinking the chart. In particular there is a holomorphic function of these sums giving \(\sum a_i\). Choose \(J\) so large that \(p-(1-2\delta)J<-\gamma-2\). Apply the function to the vector on the left in (2) with \(j=J,\ldots,J+K-1\). This gives a holomorphic function \(T(w,X^{-1})\) near \(X^{-1}=0\) with \(T(w,0)=K\lambda(w)\), since those normalized expressions are polynomials in \(X^{-1}\). At admissible points
\[
             \sum_{i=1}^K a_i=T(w,X^{-1})+O(R^{-\gamma-2}).
\]
Define \(\Phi(w,X)\) to be the polynomial part, including the constant, of \(ik(d\cdot v) X^\gamma T(w,X^{-1})/K\). Its leading term is \(\phi(w,X)\). Multiplying (E) at all \(K\) large roots and using (3), or adding the real logarithms, gives
\[
    |A(v,X)|=(1+o(1))\,|X|^m\,|\lambda(w)|^{1/2}
                                      \exp(\Re\Phi(w,X)).              \tag{5}
\]
Indeed the correction \(ik(d\cdot u)/X\) is \(O(1/R)\); \(|y_i/X|=|X|^m|a_i|^{1/2}\). This procedure avoids labeling separate close roots or choosing square roots of their phases.

### A bound in a whole spinor neighborhood

Write \(A(w,X)\) in this part for \(A(V(w),X)\). We claim on a fixed small ball about \(w_*\) there is a constant \(C'\) such that
\[
           |A(w,x)|\le C' R^m e^{\Re\Phi(w,x)}.                       \tag{6}
\]
We give the estimates because the lower cutoff in (3) is smaller than the natural size of the large roots, and the argument for those estimates on a full projective disk need not apply to this restricted neighborhood.

Truncate the null sum to a band \(N\le\ell\le J_1\), where \(N=\lfloor c_0 R^\gamma\rfloor\), \(J_1=\lceil C_0 R^\gamma\rceil\), and denote it by \(A_B\). Choose a small fixed \(\epsilon>0\) with \(\Re\Phi(w,x)>10\epsilon R^\gamma\) on the original chart. The absolute sum on any of the fixed compacts used here for \(|X|\le R\) is \(\le e^{C R^\gamma}\) by the coefficient bound, also with any fixed polynomial in degree as a factor. The part below \(N\) is at most \(e^{\epsilon R^\gamma}\) and the part above \(J_1\) at most \(e^{-R^\gamma}\), choosing \(c_0\) small and \(C_0\) large. This follows by maximizing \(\ell\log(C R/\ell^{1/\gamma})\) and summing the geometric tail. These choices allow strict margins for factors polynomial in degree and \(e^{O(R^m)}\). Fix first \(s_0>0\) so small that all absolute sums at \(|X|\le s_0 R\) cost at most \(e^{\epsilon R^\gamma}\). Take \(c_0\) small enough that \(s_0^{-N}\le e^{\epsilon R^\gamma}\). Shrinking \(c_0\) further below causes no loss.

For each target \(w'\) in a smaller closed ball about \(w_*\) use a closed ball of fixed radius \(a\) about \(w'\) in the chart and set
\[
 W(w)=R^m\exp\big(\Re\Phi(w,x)+B|w-w'|^2R^\gamma\big),\qquad
 M=\max_{|w-w'|\le a,\ 0\le s\le1}
              \frac{|A_B(w,sx)|}{s^N W(w)} .
\]
At zero use the removable value. For \(s\le s_0\) the ratio is \(o(1)\) by the absolute sum at \(s_0\) with normalization, since \(s^{\ell-N}\) is increasing. On \(|w-w'|\ge a/2\) it is \(o(1)\) by taking \(B\) large, using the global estimate. If \(M\ge1\), take a maximizer. Then \(s\ge s_0\) and \(|A(w,sx)|\ge e^{7\epsilon R^\gamma}\) for large \(R\). We prove that any such sequence satisfies (3) with \(X=sx\).

Use the norm \(\sup_{0<s\le1}s^{-N}|f(sx)|\) on band polynomials in \(X\). The multiplier \(1/(\ell-h)\), \(h<N\), has norm at most \(1/(N-h)\) by the same integral as in the disk norm. For each fixed evaluation \(X=sx\) and parameter \(y\) as in (3), freeze the radial multiplier \(Z_\ell(ky/X)\). Its operator distance to identity is \(O(R^{-1})\) apart from a Taylor remainder bounded by \(e^{-c_1 N\log R}\) per coefficient, exactly as in the proof of (F) since \(|ky/X|^2/N=O(R^{-1})\). The remainder after summation is negligible by the global bounds with \(s^{\ell-N}\le1\).

For the angular change in \(S\) use (B) of that proof with \(w,q\) as above. The spinor change \(w\mapsto w+tq\) on \(|t|=\eta j/R^\gamma,\ 1\le j\le N/2\), with fixed small \(\eta\), stays in the ball at a maximizer and changes \(W\) by at most \(e^{C j}\) since \(\log W\) is Lipschitz with constant \(O(R^\gamma)\). By Cauchy estimation in \(t\) and the binomial multiplier bound \((C j/N)^j\) in segment norm, the \(y^{-2j}\) term then costs at most
\[
                       M W(w)\left(\frac{C R^{2\gamma}}
                                            {N j |y|^2}\right)^j .
\]
These sum to \(o(M W(w))\) in the range of (3). For \(j>N/2\), bound the angular coefficients individually by Cauchy on a fixed circle in the variable \(y^{-2}\), using the global absolute estimate; the tail is bounded by \(e^{C R^\gamma}\sum_{j>N/2}(C/|y|^2)^j=o(1)\) in segment norm. This proves the relative estimate at a maximizer after applying the frozen radial multiplier to the perturbed band and including the discarded degrees. Thus (3) holds.

Now (5) gives an upper bound by \(C R^m e^{\Re\Phi(w,sx)}\). On \(s_0\le s\le1\), the derivative in \(s\) of \(\Re\Phi(w,sx)\) is at least \(c_2 R^\gamma\) by the positive leading term of degree \(\gamma\). Taking \(c_0\) small enough that \(N/s_0<c_2 R^\gamma\), the function \(\Re\Phi(w,sx)-N\log s\) is increasing. Therefore \(M\le C\) at these maxima, uniformly in the target and sequence (any failure gives an unbounded sequence of such maxima). The same conclusion holds for \(M<1\). We have proved (6) and also
\[
              |A_B(w,sx)|\le C s^N R^m e^{\Re\Phi(w,x)}
                \quad(0\le s\le1)                                    \tag{7}
\]
on the smaller ball by using each \(w\) as target.

The holomorphic functions \(G_R(w)=R^{-m} A(w,x)e^{-\Phi(w,x)}\) are uniformly bounded on this ball. At the original maximizing points \(w_s\to w_*\), they are bounded away from zero by (5). By Cauchy's derivative estimate, there is a fixed ball about \(w_*\) on which they are bounded away from zero, with uniformly bounded derivatives on a slightly smaller ball. No inference that the maximum has a holomorphic parameter selection is needed.

### Recovering the scattered field for intermediate roots

We show at the maximizing points with their ordinary frames that
\[
               R^\delta\le |y|\le R^{\gamma/2+\delta}                \tag{8}
\]
is impossible for roots. In what follows \(X=x\), \(w=w_s\) and \(q\) is the bounded spinor of the ordinary complement at this point. For \(\ell\ge0\) put \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\), and for spinors \(z\) set
\[
  U(z)=\sum_{\ell\ge0} b_\ell^{-1} x^\ell Z_\ell(k y/x)H_\ell(V(z)).
\]
The parameter \(y\) in this function is fixed when integrating. The exact identity is
\[
         S(x,y)=\frac1\pi\int_{-\pi/2}^{\pi/2}
                      U(w\cos\theta+(q/y)\sin\theta)\,d\theta .       \tag{9}
\]
Indeed the mean of the homogeneous binary form of degree \(2\ell\) in (9) is \(b_\ell H_\ell(V(w)+V(q)/y^2)\) before division by \(b_\ell\). This follows by testing the spanning powers of null linear forms as in (B) of the included proof and averaging a power \((a\cos\theta+b'\sin\theta)^{2\ell}\). Uniform convergence on compact sets follows from the coefficient estimate.

Uniformly on a sufficiently small fixed complex neighborhood of \(w_*\), for the whole range (8), we have
\[
   U(z)=R^m e^{\Phi(z,x)}
          \sqrt{\pi\gamma\phi(z,x)}\big(G_R(z)+o(1)\big),             \tag{10}
\]
using the square root on the positive real half-plane. We provide the details of the multipliers. Use
\[
       b_\ell^{-1}=(\ell+1/2)\int_0^1 t^\ell (1-t)^{-1/2}\,dt,
\]
by the beta integral. On the band, multiplication by \(\ell+1/2\) is the differential operator \((z\cdot\partial_z)/2+1/2\) on the spinor argument. By (7), taking Cauchy radii comparable to \(R^{-\gamma}\) in this argument, the resulting sum at \(s x\) has bound \(C R^\gamma s^N R^m e^{\Re\Phi(z,x)}\). The weight changes by at most a constant factor. Integration at \(t s x\) therefore bounds the band with \(b_\ell^{-1}\) in segment norm by \(C R^{\gamma/2} R^m e^{\Re\Phi(z,x)}\), using \(\int_0^1 t^N(1-t)^{-1/2}dt=O(N^{-1/2})\). The radial multiplier differs from identity by \(O(|y/x|^2/N)=o(1)\) in that norm up to the same negligible Taylor error as above. The omitted bands are negligible also with the square-root growth of \(b_\ell^{-1}\) and the factor \(e^{2k|y/x|}\).

For the leading term at \(s=1\) without the radial multiplier, the part \(t\le1-\eta\) with small fixed \(\eta>0\) is exponentially smaller than the indicated scale by (7) and the derivative estimate. For \(t\) near one use \(A(z,tx)=A(\sqrt t z,x)\). On this smaller chart the representation by \(G_R\) and its differentiation apply; restoring the discarded bands there incurs exponentially small error. The homogeneous leading term satisfies \(\phi(\sqrt t z,x)=t^\gamma\phi(z,x)\). All lower polynomial coefficients of \(\Phi\) are holomorphic and bounded with bounded derivatives here. Thus
\[
 \Re\{\Phi(\sqrt t z,x)-\Phi(z,x)\}\le-c_3 R^\gamma(1-t),
\]
and for \(t=1-\rho/R^\gamma\) the exponent difference is \(-\gamma\rho\,\phi(z,x)/R^\gamma+o(1)\) uniformly at bounded \(\rho\). The Euler derivative of the exponent in the integrand has leading term \(\gamma t^\gamma\phi(z,x)\) and error \(O(R^{\gamma-1})\), while \(G_R\) has bounded derivatives. Dominated convergence with the integrable weight \(\rho^{-1/2}e^{-c_3\rho}\), equivalently on every convergent subsequence of the scaled leading coefficient, yields (10) by the complex Laplace integral of \(\rho^{-1/2}\). All error estimates in the bracket are absolute and uniform.

### A single Gaussian contribution

Write \(w_R=w_s\) for the maximizing spinor in (9). The phase on a fixed small complex disk about \(\theta=0\) is
\[
          f_R(\theta)=R^{-\gamma}
           \Phi(w_R\cos\theta+(q/y)\sin\theta,x).
\]
Uniformly for (8) this tends with all derivatives on smaller disks to
\[
             f_\infty(\theta)=\alpha\cos^{2\gamma}\theta,\qquad
                \alpha=ik(d\cdot v_*)\lambda_*\xi^\gamma>0 .
\]
Here \(\alpha\) equals the positive limit of \(L/R^\gamma\) by (1), and the homogeneity gives the displayed cosine power. The limiting second derivative at zero is \(-2\gamma\alpha\). Thus there is a unique critical point \(\theta_R=o(1)\) on a sufficiently small fixed disk for large \(R\), by Rouché's theorem for the derivative. Take a fixed sufficiently small \(\eta>0\); deform the segment \([-\eta,\eta]\) to \(\theta_R+[-\eta,\eta]\) with two short straight end connectors. The integrand is entire in \(\theta\). All these short pieces stay in the chart for (10). On the shifted segment the real part drops from the critical point by at least \(c_4|\theta-\theta_R|^2\), by the uniform second derivative bound. The connectors have a fixed strict deficit for large \(R\).

The rest of the real integration interval contributes exponentially less. We give the bound since global growth in other spinor directions need not be the local value. Choose a fixed \(a_0>0\) small. Where \(|\cos\theta|\ge a_0\) write the spinor as \(\cos\theta\,z'\), with
\[
                   z'=w_R+q\tan\theta/y=w_R+O(R^{-\delta}/a_0).
\]
On the band the sum equals the sum at \(z'\) evaluated at \(s x,\ s=\cos^2\theta\), with the original frozen argument \(ky/x\) in the radial multiplier. The segment bound in the proof of (10) after application of both multipliers is \(C R^{m+\gamma/2}s^N e^{\Re\Phi(z',x)}\) up to negligible absolute Taylor errors. Uniformly \(\Re\Phi(z',x)=(\alpha+o(1)) R^\gamma\); away from \((-\eta,\eta)\), \(s^N\le e^{-c_5 R^\gamma}\). The discarded bands cost at most \(e^{\epsilon R^\gamma}\) up to fixed factors with the earlier strict margins. Where \(|\cos\theta|<a_0\) the spinor has norm \(O(a_0)+o(1)\), hence by homogeneity the absolute sum is bounded by \(\exp((C a_0^{2\gamma}+o(1))R^\gamma)\) using the growth estimate and \(e^{2k |y/x|}\). Taking \(a_0\) small proves the strict deficit everywhere required.

Apply (10) on the shifted segment. After dividing by \(R^{m+\gamma/2}\) and the exponential, the amplitude there is
\[
                 \sqrt{\pi\gamma\,\phi(z,x)/R^\gamma}\,
                                 (G_R(z)+o(1)),
        \qquad z=w_R\cos\theta+(q/y)\sin\theta .
\]
Its leading term has uniformly bounded derivatives and modulus bounded below at the critical point. On setting \(\theta=\theta_R+R^{-\gamma/2}h\), the exponent after subtraction of its critical value tends to \(-\gamma\alpha h^2\) on bounded intervals of real \(h\), with the uniform Gaussian domination already proved. The integral consequently equals \(R^m e^{R^\gamma f_R(\theta_R)}\) times the leading amplitude at the critical point times \(\sqrt{\pi/(\gamma\alpha)}/\pi\), with an additive \(o(1)\) inside that final scaled factor. This is a single nonzero contribution, uniformly in (8). In particular
\[
                         \log |S(x,y)|=(\alpha+o(1))R^\gamma.
\]
On the other hand the logarithm of the modulus of the right side of (E) in (8) is bounded above by \(O(\log R+R^{\gamma+2\delta-1})=o(R^\gamma)\). Thus (8) contains no roots.

### Determinants and return to the wall

At these maximizing points there are now at most \(K\) roots with \(|y|>R^\delta\), by (8) and the upper-range analysis. Take \(n>K\) sufficiently large to meet (7) of the transform, possible since \(\delta<1/(1+b)\). The upper bound for the determinant in its proof holds at the moving frame, since (3) there and the root size bound are uniform on compact frame sets. Specifically for each sufficiently large fixed shift \(j\) the bound is
\[
                C_j R^{[K/(1-b)+(n-K)\delta]j+C_n}.
\]
The polynomial order of vanishing at \(X=0\) is at least \(n(j-1-b)/(1+b)\). If this determinant were a nonzero polynomial on the frame variety and \(X\), its leading coefficient would be nonzero at the limiting frame by our initial choice, and all lower coefficients remain bounded. Thus even on this moving sequence it must have growth of at least the indicated order of vanishing. This contradicts the strict exponent inequality for every sufficiently large \(j\). Therefore (5) of the power sum transform holds identically for all those shifts. The rank argument of the transform proves algebraicity of \(D\).

For each realization we may choose a component containing an open lifted wall patch as in the final angular appendix. Its image by \((t,\omega)\mapsto t\omega\) has irreducible Zariski closure of dimension two since the map is a two-sheeted algebraic cover over \(z\cdot z\ne0\). The singular locus cannot contain the real analytic patch by its complexification and the dimension bound. The closure agrees with its conjugate by the same identity on the smooth real patch, so its irreducible polynomial can be scaled to be real. This gives the claimed wall patch.

## Included proofs
# Integer growth order at a physical puncture

### Integer growth statement

Under the physical hypotheses of the Appendix, write \(V(w)=(w_1^2-w_2^2,i(w_1^2+w_2^2),2w_1w_2)\). Use its \(H_\ell\) and put
\[
 A(v,x)=\sum_{\ell\ge0} H_\ell(v)x^\ell,\quad
 L(R)=\log\max\{e,\ |A(V(w),x)|:\ |w|=1,\ |x|\le R\}.
\]
The maximum with \(e\) means the maximum of \(e\) and all the indicated moduli. Take \(D\) as in that Appendix. Suppose
\[
                1<\gamma=\limsup_{R\to\infty}\frac{\log L(R)}{\log R}
                           <\infty .
\]
Then \(\gamma\) is an integer and \(0<\limsup L(R)/R^\gamma<\infty\). In particular the scattered harmonic coefficients obey (1) of the Appendix with \(g=\gamma\). Furthermore, in the notation of that power sum transform, the degree in \(x\) of \(P_{2j}\) over the frame variety equals \((\gamma+1)j\) for every sufficiently large integer \(j\), and
\[
                       \limsup_{l\to\infty}h_l/l
                                      =(\gamma-1)/(\gamma+1).
\]
There is a sequence of frames and moduli at large positive growth with a nonempty bounded number of large transformed roots, all having the same leading square in the sense proved below. This is a restriction for one physical illumination, conditional on finite order greater than one. No hypothesis of algebraic dependence of the wall is made.

### Proof of integer growth

### Choosing a sequence and a generic direction

All constants in the proof are for fixed physical data. We use \(H_\ell\) also off the null cone. Put \(M_\ell=\max_{|w|=1}|H_\ell(V(w))|\). On each fixed compact set the estimate
\[
                        |H_\ell(z)|\le C^{\ell+1}M_\ell                 \tag{A}
\]
holds. Indeed for any spinors \(w,q\),
\[
 [Y^a]H_\ell(V(w)+Y V(q))
   =\frac{\binom{\ell}{a}}{\binom{2\ell}{2a}}
                      [s^{2a}] H_\ell(V(w+s q)).                       \tag{B}
\]
The identity follows on \((V(h)\cdot z)^\ell\) from \(V(h)\cdot V(w)=-2\det(h,w)^2\); they span the harmonic polynomials since the binary powers on restriction span the \(2\ell+1\) dimensional binary space and that is the dimension of the harmonic space. Real unit vectors are sums of two bounded null vectors by taking half of the vector plus or minus \(i/2\) times a real perpendicular unit vector. The parametrization is onto by taking square roots of the first two circular combinations, and bounded null vectors lift to bounded spinors. Apply (B) on \(|s|=1\) and sum to give the estimate on the sphere. Polarization costs at most \(\ell^\ell/\ell!\) on real unit inputs by the signed polarization formula and complexification then costs at most a fixed exponential on compacts. This proves (A). Cauchy gives \(M_\ell R^\ell\le\exp L(R)\); using \(R=\ell^{1/g}\) with any fixed \(g>\gamma\) proves (1) of the Appendix for that \(g\). We can thus use its conclusions for one fixed such \(g\) and an integer \(p>g\). These estimates also justify all entire sums. In the physical problem the expansion comes from separation on each positive sphere; the normalized outgoing Hankel multiplier is the one displayed in the Appendix. Its convergence to one at each fixed argument follows by dominated convergence in its finite sum, giving infinite radial convergence for the null series from separation at arbitrarily small real radii and polarization.

Use a sequence \(R\to\infty\) with
\[
       L(R)=R^{\gamma+o(1)},\qquad L(C_0 R)\le C_0^{\gamma+1} L(R),    \tag{C}
\]
where \(C_0\) is a sufficiently large fixed absolute constant as specified below. If \(L(R)/R^\gamma\) is unbounded, start on a sequence on which it tends to infinity. Otherwise start on any sequence realizing the order. From each starting point replace \(R\) by \(C_0 R\) while the second condition fails. The iteration stops by finite order, preserves the lower bound on the logarithmic exponent up to the starting error, and preserves the divergence of the type ratio in the first case.

Take maximizing unit spinors for \(L(R)\) with maximizing \(x_0,\ |x_0|=R\). Pass to a subsequence where the spinors tend to a unit spinor. We can choose a **fixed** spinor \(w_0\), \(1/2<|w_0|<2\), on a further subsequence, such that
\[
                       \log |A(V(w_0),x_0)|\ge L(R)/2 .
\]
Indeed in a fixed small real four-dimensional ball about each maximizing spinor, the mean of the log modulus is at least the centre value by subharmonicity, and the upper bound there is \(L(4R)\le C L(R)\). Thus the sets achieving half the value have measure bounded below inside a common bounded annulus, and their limsup has positive measure. We may in addition avoid any prescribed countable union of proper complex algebraic subsets. In particular \(d\cdot V(w_0)\ne0\), the exceptions for all the top derivatives in (4) of the Appendix are avoided, and we choose a complementary null vector \(u_0\), \(2V(w_0)\cdot u_0=1\), at which **every** nonzero leading coefficient of \(P_j\) in \(x\), \(j>2p\), is nonzero. For the last condition exclude first the projective directions where a coefficient vanishes for all complements, then avoid countably many exceptional values on the affine spinor parameter line of complements. These are proper exclusions by the same rational parametrization as in the Appendix.

Put \(r_0=1/\log R\), take a fixed unit spinor \(w_1\) independent of \(w_0\), and set
\[
 h(s)=1-|s|^2/r_0^2,\qquad w_s=h(s)(w_0+s w_1),\qquad v_s=V(w_s)
                          \quad (|s|\le r_0).
\]
Maximize \(|A(v_s,x)|\) over this disk and \(|x|=R\), calling its logarithm \(L\). Thus \(L(R)/2\le L\le C L(R)\). The maximizing \(s\) has \(|s|\le b_0 r_0\) for an absolute \(b_0<1\) for large \(R\). To see this, for each \(\ell\) let \(N_\ell=\sup_s |H_\ell(v_s)|\). The unweighted binary polynomial in \(s\) has degree at most \(2\ell\) so its maximum up to \(r_0\) is bounded by \(2^{2\ell}\) times its maximum up to \(r_0/2\), where \(h\ge3/4\). Thus outside \(b_0 r_0\) one has \(|H_\ell(v_s)|\le 2^{-\ell}N_\ell\) for \(b_0\) sufficiently near one. Also \(N_\ell R^\ell\le e^L\) by Cauchy. The sum of the first \(\lfloor L/\log^2 R\rfloor\) degrees is at most \(e^{o(L)}\) by bounded coefficients on fixed compacts. Summing the remaining geometric estimates proves the assertion.

Keep these maximizing \(s,x\) and write \(v=v_s\), passing to a subsequence on which \(v\to c V(w_0),\ c>0\), \(x/R\) converges. Use the ordinary complementary vector \(u=u_0/(2v\cdot u_0)\). All the nonvanishing chosen above persists at this limit by the scaling covariance in the Appendix. In differentiations in the variable \(X\) below, the frame is held fixed at its value for this \(R\).

### A uniform bound for all transformed roots

For this ordinary frame, and also for complementary spinors of size \(O(\log R)\), we claim for \(|X|\le2R\), \(X\ne0\), that
\[
                 y\in Y(X)\quad\Longrightarrow\quad
                           |y|\le C\sqrt{R L}.                         \tag{D}
\]
The constant in front of \(\log R\) can depend on the limiting frame. Here is a proof keeping track of the dilation in (C). Use the angular rotation annulus in the Appendix, with central norm \(W\). The rotations have uniformly bounded norm, and the boundary lower bound for \(|d\cdot\omega-1|\) is at least \(5W\). On it, for \(|t|\ge W/(B R)\) with a large fixed \(B\), one has
\[
                 \log^+ |A_\pm(1/t,\omega)|\le C_B L+C k |t|.
\]
Indeed bound the stripped finite multipliers by \(e^{k|t|}\) and sum the harmonic powers by (A) and the coefficient bound at \(C_0 R\). Take \(C_0\) large enough in terms of \(B\), the absolute norm bound in (A) on the complex unit ball and the rotation constants, so a geometric tail is available. On the locus of zeros use the two incident equations. For \(W\) large this bounds \(k|\Im(t(d\cdot\omega-1))|\) by \(C_B L+C k|t|\) when \(|t|\ge\max(1,W/(B R))\). Below that threshold the trivial bound is \(Ck(W+W^2/(B R))\). To bound the term depending on \(|t|\), use the full angular modulus estimate of the Appendix.

Set \(T(W)=\sup\{|t|:(t,\omega)\in D,\ |\omega|\le W\}\), taking zero for the empty set. The tangent argument of the Appendix with
\[
             M_W=C_B L+C k(T(C_1 W)+W+W^2/(B R))
\]
gives, at every centre of norm \(W\) above the fixed threshold,
\[
         |t|\le C_B' L/W + C_2(1+ W/(B R)+T(C_1 W)/W).
\]
Here \(C_1,C_2\) are absolute geometric constants independent of \(B\) and \(C_2\) in particular is independent of \(k\), by cancellation in the tangent inversion. The Appendix already gives \(T(C_1 W)=O(W^b)\), \(b<1\), so the last term is harmless. If \(|y|\ge\sqrt{RL}\), \(W=|yv+u/y|\) lies between absolute positive multiples of \(|y|\) since the chosen spinors are in fixed bounds and \(u=O(\log^2 R)\). Now \(|t|\ge |y|/(2R)\) gives (D) on choosing \(B\) sufficiently large absolutely, then \(C_0\) as specified. This uses \(L/R\to\infty\). All fixed coefficient estimates on bounded spinor sets of norm at most 10 below can also be accommodated by enlarging the initial \(C_0\) absolutely.

### The scattered sum near a maximum

Fix \(\delta=1/10\). With \(u'=V(q)\) complementary at \(v\), write
\[
 S(X,y)=\sum_{\ell\ge0} X^\ell Z_\ell(k y/X)
                          H_\ell(v+u'/y^2),\qquad
 \mathcal E(X,y)=ik\big((d\cdot v)y^2+d\cdot u'\big)/X .
\]
On \(Y(X)\) for that frame,
\[
                         S(X,y)=-(y/X)e^{\mathcal E(X,y)}.             \tag{E}
\]
For any fixed \(C_3\), uniformly for \(|X-x|\le c_* R/L\) with \(c_*\le1\) and \(|y|\le C_3\sqrt{R L}\),
\[
                         S(X,y)=A(v,X)+o(e^L)                         \tag{F}
\]
in the following two ranges:
* \(|q|=O(\log R),\quad |y|\ge R^{\gamma/2+\delta}\);
* \(|y|\ge R^\delta\), with \(q\) within \(R^{-A_0}\) along the complementary spinor line of the special choice below, for \(A_0=2\gamma+4\). More precisely this means \(q=q_*+z w_s,\ |z|\le R^{-A_0}\).

To define \(q_*\), normalize
\[
            h(s)\{B'(w_0+s w_1)+w_1\},\quad
            B'=2\partial_s\log h(s)
\]
by a scalar to give \(-4\det(w_s,q_*)^2=1\). This scalar is bounded above and below by positive constants in modulus since \(|s|\le b_0 r_0\) and \(w_0,w_1\) are independent. The spinor is \(O(\log R)\). If \(w_s+\tau q=a(\tau) w_{s'}\) with \(|s'|<r_0\), then in this second range
\[
          \log |a(\tau)|\le C\log^2 R\,|\tau|^2+C R^{-A_0}|\tau|
\]
for \(|\tau|\le c/\log R\). Indeed dividing by the first coordinate in the basis \(w_0,w_1\) gives \(s'=s+\lambda\tau/(1+(\lambda B'+z)\tau)\) for the normalizing scalar \(\lambda\). The linear term in \(\log|1+(\lambda B'+z)\tau|+\log h(s)-\log h(s')\) is \(\Re(z\tau)\). In the first range with arbitrary such \(q\), the same chart gives a bound \(C\log^2 R\,|\tau|\) for \(|\tau|\le c/\log^2 R\).

We prove (F). Truncate to \(N=\lfloor L/\log^2 R\rfloor\le\ell\le J=\lceil C_4 L\rceil\). Smaller degrees are bounded in absolute sum by \(e^{o(L)}\) since \(k |y/X|=O(\sqrt{L/R})\), \(|Z_\ell(b')|\le e^{2|b'|}\), and the angular argument is bounded. Larger degrees cost at most \(e^{-L}\) by (C), (A) and Cauchy at \(C_0 R\) for sufficiently large fixed \(C_4\). This also holds for the pure null sums on the full spinor disk. The null band polynomial on \(|X|\le R\) has norm at most \(2e^L\) for every \(s\) in the disk, and on \(|X|\le R(1+2/L)\) at most \(C e^L\) by the exterior polynomial inequality with degree \(J\).

For clarity about estimates on multipliers, on polynomials with degrees between \(N,J\), with a disk sup norm, multiplication of the \(\ell\)-th coefficient by \(1/(\ell-c')\) for real \(c'<N\) has norm at most \(1/(N-c')\). Integrate the polynomial at \(t X\) against \(t^{-c'-1}\) over \(0<t<1\), using the zero of order \(N\) at zero. With the parameter \(b'=ky/X\) frozen at the point of evaluation, \(Z_\ell(b')\) acts by the identity plus \(o(1)\) in this norm. Indeed use its Taylor expansion through degree \(2\lfloor N/4\rfloor\)
\[
         \sum_{a=0}^{\lfloor N/4\rfloor}
                  \frac{(b')^{2a}}{2^a a!\prod_{h=1}^a (2\ell-2h+1)} .
\]
The equation \(Z''-2\ell Z'/b'+Z=0\) obtained from the finite sum gives these coefficients and vanishing odd coefficients in this range. Cauchy's estimate at radius \(N\) with \(e^{2N}\) gives an error \(O(e^{-cN\log R})\) per degree by \(|b'|\le C\sqrt{L/R}\), absorbing even the cost \(J\) of summing individual coefficients. The nonconstant Taylor terms cost at most \(\exp(C|b'|^2/N)-1=o(1)\) by the multiplier bound.

Apply (B) to the band polynomial at \(w_s+\tau q\) on the same enlarged \(X\)-disk. Its norm there is bounded by \(C e^L\max(1,|a(\tau)|^{2J})\) by the spinor representation and the polynomial inequality. In the first range the coefficient of \(\tau^{2h}\), \(1\le h\le N/2\), therefore costs at most \(C e^L(C J\log^2 R/h)^{2h}\) by Cauchy. In the second range it costs at most \(C e^L(C J\log^2 R/h)^h\) by using radius \(c\sqrt{h/J}/\log R\). The extra linear error is harmless since \(J R^{-A_0}\to0\). Now
\[
       \binom{\ell}{h}/\binom{2\ell}{2h}
                  =\frac{(2h)!}{4^h h!}
                        \prod_{a=0}^{h-1}(\ell-a-1/2)^{-1}
\]
has multiplier norm \(\le(C h/N)^h\). After multiplying by \(|y|^{-2h}\), the sum over these \(h\ge1\) is \(o(e^L)\) since \(J^2\log^4 R/(N |y|^2)=o(1)\) in the first range, and \(J\log^2 R/(N |y|^2)=o(1)\) in the second. For \(N/2<h\le\ell\le J\) apply the first, arbitrary-complement Cauchy estimate to one degree with radius \(c h/(\ell\log^2 R)\), using \(N_\ell R^\ell\le e^L\). Even without the binomial improvement each term is bounded by \(C e^L (C J\log^2 R/(h|y|))^{2h}\), summable with negligible cost in both ranges. Thus the angular perturbation is \(o(e^L)\) in band norm. Applying the frozen radial multiplier finishes (F).

The null sum is \(O(e^L)\) on \(|X-x|\le R/L\) by the band norm, so for a small fixed \(c_*>0\), \(|A(v,X)|\ge e^L/2\) on \(|X-x|\le c_*R/L\) by Cauchy's estimate. Put \(\mu=x A_x(v,x)/A(v,x)\); then \(|\mu|=O(L)\). At \(X=x\) in the large annulus \(|y|\asymp\sqrt{RL}\), (F) and Cauchy in both variables give
\[
           X S_X/S=\mu+o(L),\qquad y S_y/S=o(1).                       \tag{G}
\]
Only large annuli of fixed relative widths are used for these derivatives. In particular \(\Re\mu=\mu\ge0\) by angular maximality and radial monotonicity at this point, though just its bounded ratio to \(L\) is needed.

### Nonempty large group and its first variation

By (D), (E), (F), for every \(X\) in the small disk about \(x\), each root above the respective lower cutoff in (F) must satisfy
\[
       \Re\!\left(ik(d\cdot v)y^2/(X L)\right)=1+o(1),\qquad
                    c_5\sqrt{R L}\le |y|\le C_5\sqrt{R L},            \tag{H}
\]
uniformly, taking real logarithms of moduli and using the polynomial bounds on all parameters. The upper constant can be chosen strictly larger than needed, and the lower one strictly smaller. The first range cutoff lies strictly below this annulus since \(\delta<1/2\). The number of such large roots is constant when \(X\) varies in this disk or \(q\) travels on a segment between any of the special choices and the ordinary one with fixed determinant. Indeed the two annulus boundaries are free of roots throughout, the segment is \(O(\log R)\), and the argument principle applies to the holomorphic product \(B_X(y)\) constructed in the Appendix. Either lift of the ordinary complement can be used to match determinant.

The number is positive for large \(R\). Otherwise at \(X=x\) for the entire small disk of special complements all roots have \(|y|< R^\delta\). To use (3) there note that its proof for the bound on unit and smaller circles needs just (11) in the Appendix and zero mean beyond all roots. With \(u'=O(\log^2 R)\) the right side in that estimate gains only a fixed power of \(\log R\) by (10). Consequently
\[
                 |P_j(x;v,u')|\le C_j R^{p+1+\delta j}
\]
for each fixed sufficiently large \(j\). In (4) of the Appendix use a bounded reference spinor for the ordinary complement, with centre on the parameter line of size \(O(\log R)\) at the special complement. The proof still works because all lower polynomial powers differentiated at that centre cost only fixed powers of \(\log R\), and the top derivative is independent of the centre. The limiting direction was chosen to avoid its zeros. Hence the maximum is at least \(c_j R^{L_j-A_0 d_j}\) for the sequence in that result. Since \(L_j/j\to 1/(1-\kappa)\ge1\) and \(d_j=o(j)\), a fixed large member contradicts the upper bound. This proves positivity.

Use the ordinary complement henceforth. At \(X=x\) every large root is a simple zero in \(y\) of the plus total by (E), (G), (H), since the logarithmic derivative of the right side in \(y\) multiplied by \(y\) is \(1+2ik(d\cdot v)y^2/x\) of size comparable to \(L\). Therefore it is simple also on the reduced divisor and varies holomorphically locally with \(X\), by local division. Define
\[
                    Z=ik(d\cdot v)y^2/(x L).
\]
For each such branch put \(D_y=x y'(x)/y(x)\). Differentiating (E), evaluated only on that branch, gives
\[
 \mu+o(L)+o(1)D_y=D_y-1+L Z(2D_y-1)-ik(d\cdot u)/x .
\]
Thus uniformly
\[
                   2D_y=1+\frac{\mu}{L Z}+o(1).                      \tag{I}
\]
There is no differentiated asymptotic identity at a moving maximum in this step.

### Limiting moments on a vertical line

Write \(N_R\) for the number of large roots. It is positive and polynomially bounded by (3) or the unit circle counting estimate in its proof. Pass to a subsequence so that
\[
          \log N_R/\log R\to s\ge0,\qquad \mu/L\to q\in[0,\infty)
\]
and the probability measures of the \(Z\)'s, with equal weights \(1/N_R\), converge weakly to \(\nu\). By (H) the support is on a compact vertical segment \(\Re Z=1\). Put \(m_j=\int Z^j\,d\nu\).

For every sufficiently large fixed integer \(j\), the small roots contribute \(o((R L)^j)\) to \(P_{2j}(x;v,u)\) and to \(x\,\partial_x P_{2j}\). Indeed on the whole disk \(|X-x|\le c_* R/L\) the contribution to the power sum is \(O_j(R^{p+(\gamma+2\delta)j})\) by (3) and the gap. It is holomorphic by subtracting the trace of the large group from \(P_{2j}\); this large trace is holomorphic by the fixed annulus contour integral with logarithmic derivative, including at collisions. Differentiating by Cauchy thus costs only \(O(L)\) after multiplication by \(x\), absorbed by the gap \(1-2\delta>0\) for large fixed \(j\). Consequently at the maximizing point, with \(E=x L/(ik(d\cdot v))\),
\[
 \frac{P_{2j}}{N_R E^j}\longrightarrow m_j,\qquad
 \frac{x\partial_x P_{2j}}{N_R E^j}
                \longrightarrow j(m_j+q m_{j-1})                     \tag{J}
\]
by (I). The normalization is taken after differentiation.

For a nonzero polynomial \(P_{2j}\), let \(D_{2j}\) denote its degree in \(x\). Our choice of frame gives a leading coefficient bounded away from zero along the subsequence and bounded lower coefficients. Thus \(x\partial_x P_{2j}/P_{2j}\to D_{2j}\), and whenever \(m_j\ne0\), comparison of powers in (J) gives
\[
                              D_{2j}=(\gamma+1)j+s.
\]
If \(m_j=0\) the derivative limit in (J) must be zero too, whether or not \(P_{2j}\) vanishes identically. Hence for all sufficiently large \(j\),
\[
                        (\gamma j+s)m_j=j q m_{j-1}.                 \tag{K}
\]

No tail of these moments can vanish. Indeed on the vertical segment the polynomials in \(Z\) are uniformly dense in continuous functions by real polynomial approximation in the imaginary coordinate, and \(Z\) never vanishes. Thus \(q>0\) and all sufficiently high moments are nonzero. We show that (K) requires \(s=0,\ q=\gamma,\ \nu=\delta_1\). For \(s>0\) set \(\alpha=s/\gamma,\ r=q/\gamma\), and let \(\tau\) be the law of \(r t\) for \(0<t<1\) with density \(\alpha(1-t)^{\alpha-1}dt\). For \(s=0\) use the point mass at \(r\). Its moments are positive and satisfy (K) by a single integration by parts or by evaluation of the point mass. Thus the moments of \(\nu\) on a tail are those of \(c\tau\) for a fixed \(c\ne0\). The difference multiplied by a sufficiently high power of \(Z\) annihilates every polynomial. It is zero: the union of the vertical segment and the real interval \([0,r]\) has connected complement and empty interior, so polynomial approximation applies. Alternatively, its Cauchy transform vanishes near infinity by expansion, then off the union by connectedness, then almost everywhere by planar measure zero; the distributional \(\partial_{\bar z}\) identity for the locally integrable Cauchy kernel gives zero measure. Since \(\nu\) and \(\tau\) have no mass at zero, \(\nu=c\tau\). Comparing supports and mass proves the assertion.

We conclude \(D_{2j}=(\gamma+1)j\) for every sufficiently large integer \(j\), and subtracting successive degrees proves integrality of \(\gamma\). In particular, at this stage we only use concentration in the weak sense. To get an actual bound on the number, (J) gives for two consecutive sufficiently large indices
\[
               \frac{P_{2j+2}}{P_{2j}}=(1+o(1))E .
\]
Their leading coefficients tend to nonzero limits, so taking moduli and comparing degrees gives \(L/R^\gamma\) tending to a finite strictly positive number on this subsequence. Then (J) for one of the indices gives bounded \(N_R\). Weak concentration now implies \(Z\to1\) uniformly over every large root on this sequence.

Since \(L\) and \(L(R)\) are comparable, the conclusion on this subsequence proves positive limsup type and rules out the unbounded type sequence permitted in (C). Hence \(L(R)=O(R^\gamma)\) globally. Cauchy and (A) give the coefficient bound with \(g=\gamma\). Finally the degree cutoff in (2) of the Appendix, for \(P_{2j}\) of degree \((\gamma+1)j\), requires \(h_{(\gamma+1)j}\ge(\gamma-1)j\). The degree estimate with \(g=\gamma\) gives the reverse limsup bound, completing the proof.

## Appendix. Power sum transform and angular estimate
# A power sum transform for a simultaneous divisor at a physical puncture

### Power sum hypotheses and conclusions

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

### Proof of the transform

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


