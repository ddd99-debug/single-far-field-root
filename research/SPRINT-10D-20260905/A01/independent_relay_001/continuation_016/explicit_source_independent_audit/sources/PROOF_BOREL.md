# A candidate tangential lower for the complete explicit source

AUTHOR CANDIDATE, pending root's independent verification. Dependencies are the exact N5,N9--N11,N15a,N18,N21 definitions and the complete proofs in PROOF_KERNELS.md. No actual forced recurrence is solved or replaced here. The theorem concerns the complete explicit Psi1 and every retained error satisfying the stated envelope; it is not an inverse-obstacle uniqueness theorem.

## 1. The scalar core, with a proved sectorial estimate

Let
\[
 K(z)=\sum_{n\ge0}\frac{z^n}{\Gamma(n+3/2)^2},\qquad \lambda=\sqrt z
\]
with the square root in the right half-plane on the slit plane. For each closed sector |arg z|<=pi-epsilon,
\[
 K(z)=\frac{e^{2\lambda}}{2\sqrt\pi\lambda^{3/2}}
               (1+O(|\lambda|^{-1})).                 \tag{B1}
\]
Here and below powers of lambda use its logarithm in that half-plane.

We supply the argument. Define I0(t)=sum (t^2/4)^n/(n!)^2. Expanding two exponentials and extracting the constant Fourier coefficient gives
\[
 I_0(t)=\pi^{-1}\int_0^\pi e^{t\cos v}dv.
\]
For |arg t|<=pi/2-epsilon, split this integral at a small fixed h. The remote interval is exponentially smaller than e^t. On [0,h], cos v=1-v^2/2+O(v^4), and
\[
 |e^{t(\cos v-1)}-e^{-tv^2/2}|
 \le C|t|v^4 e^{-c|t|v^2}.
\]
Its integral is O(|t|^{-3/2}); the Gaussian integral is sqrt(pi/(2t)), first on t>0 by squaring the ordinary Gaussian integral and then in Re t>0 by holomorphy. Therefore I0(t)=e^t/(sqrt(2pi t))(1+O(1/|t|)), uniformly in that sector. Also |I0(t)|<=e^{Re t} whenever Re t>=0, directly from the same integral.

The beta integral, proved by the elementary gamma integral or repeated integration by parts and a change of variable, yields the exact identity
\[
 K(z)=\frac1\pi\int_0^1\int_0^1
  \frac{I_0(2\lambda\sqrt{tu})}{\sqrt{(1-t)(1-u)}}\,dtdu.       \tag{B2}
\]
Indeed each coefficient uses Gamma(n+1)/Gamma(n+3/2)=pi^{-1/2} integral_0^1 t^n(1-t)^{-1/2}dt. The integrable positive weights justify absolute termwise integration.

Near t=u=1 put x=1-t,y=1-u. Then 2lambda sqrt(tu)=2lambda-lambda(x+y)+O(lambda(x+y)^2). The same exponential remainder estimate used for I0, now integrated against x^{-1/2}y^{-1/2}, gives relative O(1/|lambda|). The leading two moments each equal sqrt(pi/lambda). The complement of a fixed small endpoint square is exponentially smaller by |I0|<=exp(2 Re(lambda)sqrt(tu)). These estimates are uniform on the fixed sector; they give B1 with constant 1/(2sqrt(pi)). They also prove the elementary global bound C exp(2 Re sqrt(z)) on the slit plane, with harmless polynomial factors after any fixed Euler derivative. Such derivatives can be taken in B2: differentiating its I0 integral introduces only a fixed polynomial in lambda of that degree.

For f in A_ent with polynomial part of degree d>=0 and leading coefficient h!=0, define
\[
 K_f(z)=\sum_{n\ge0}\frac{f_n z^n}{\Gamma(n+3/2)^2}.
\]
For each closed sector as above,
\[
 K_f(z)=\frac{h}{2\sqrt\pi}\lambda^{d-3/2}e^{2\lambda}
                         (1+O(|\lambda|^{-1})).        \tag{B3}
\]
To prove it, apply K1 with a fixed sufficiently large T:
\[
 K_f(z)=p(z\partial_z)K(z)+\int_0^T k(s)K(e^{-s}z)ds+K_{\epsilon,T}(z).
\]
The first term has B3 by differentiating the uniformly analytic expansion B1 on a slightly larger sector. This differentiation is legitimate by Cauchy's estimate for the normalized analytic remainder, on circles proportional to |lambda| inside that larger sector. The integral is O(|lambda|^{-1}) times the size of K(z), by splitting s at a small constant, then using Re lambda(1-e^{-s/2})>=c|lambda|s near zero. The remote part is exponentially smaller. Its local error estimate follows exactly as in B1; no integral to infinity of k is asserted. Finally
\[
 |K_{\epsilon,T}(z)|\le C_T K(e^{-T}|z|).
\]
Choose T so large that e^{-T/2}<min cos(arg(lambda)) on the sector. B1 on the positive axis makes this error exponentially smaller than B3, even with arbitrary finite entries. This is where the actual analytic representation with every fixed cutoff, rather than all formal inverse powers, is essential. With degree at most d, the same proof gives the corresponding upper bound. Finite smaller positive scales c^j z, 0<c<1, contribute exponentially smaller terms in any such closed sector.

## 2. Borel identities and endpoint integral bounds

For an entire F of type at most b write
\[
 \mathcal B F(\zeta)=\sum_{n\ge0}n![w^n]F\,\zeta^{-n-1},\quad |\zeta|>b.
\]
If A(w)=sum tau^n f_n w^n/(n! Gamma(n+3/2)^2), then exact absolute rearrangement initially for |zeta|>g gives
\[
 \mathcal B(e^{gw}A(-w))(\zeta)
 =\frac1{\delta}K_f(-\tau/\delta),\qquad \delta=\zeta-g.       \tag{B4}
\]
The sum over the exponential index uses sum_q (q+m)!g^q/(q! zeta^{q+m+1})=m!/(zeta-g)^{m+1}. Absolute convergence follows by replacing |zeta|-g for its denominator and the factorial-square core for the other index. Also
\[
 \mathcal B(wF)=-\partial_\zeta\mathcal BF,\qquad
 \mathcal B(F^{(k)})=\zeta^k\mathcal BF-
                   \sum_{m<k}m![w^m]F\,\zeta^{k-m-1}.        \tag{B5}
\]
All finite polynomials in B5 are retained.

We need upper bounds for endpoint integrals, not just B4 at one point. Put zeta=b+iy, y>0, delta0=iy, lambda0=sqrt(-tau/delta0), and
\[
 H_d(y)=y^{-1}|\lambda_0|^{d-3/2}e^{2\Re\lambda_0},\qquad
 H_{d,k}(y)=H_d(y)(|\lambda_0|/y)^k\quad(k=0,1).       \tag{B6}
\]
A fixed source block e^{gw}w^k A(-w), with scalar polynomial degree at most d, after scaling so its maximal carrier is b and maximal radiation scale is tau, has Borel upper C H_{d,k}(y) along that path, up to a function bounded near b. Integrating any such block over a bounded analytic or continuous kernel in a carrier parameter which decreases smoothly and nondegenerately from b gains O(y^{3/2}). The statement allows simultaneously decreasing its positive radiation scale by the same dilation. It is uniform on fixed compact ranges of those parameters.

Here is the full quantitative justification of that last assertion. If x>=0 is the carrier loss, the relevant phase is at most
\[
 2\sqrt\tau\,\Re\sqrt{-1/(x+iy)}.
\]
For 0<=x<=y, differentiating
\[
 \Re\sqrt{-1/(x+iy)}
 =\left(\frac{\sqrt{x^2+y^2}-x}{2(x^2+y^2)}\right)^{1/2}
\]
shows that it is at most (2y)^{-1/2}-c x y^{-3/2}, with a fixed c>0. On x>=y it is smaller than its value at zero by c y^{-1/2}. A decreasing radiation numerator only improves these inequalities. On 0<=x<=y the sector in B3 is fixed, for example |arg(-1/(x+iy))|<=3pi/4; all algebraic factors are comparable to B6. Integration of exp(-c x/y^{3/2}) gives C y^{3/2}. On x>=y, use B2 and its derivative bounds, with polynomial factors, to retain the phase bound even when the argument approaches the negative axis; its exponential gap absorbs every polynomial loss. The scalar cutoff errors are bounded separately by C_T K(e^{-T}tau/|x+iy|); choose T large enough that their exponential constant is strictly below the endpoint value. The same applies to finitely many smaller positive radiation scales. Thus the estimate controls the WHOLE parameter interval, including the remote part and all exact scalar errors. Fixed w factors are handled by B5; they cost at most |lambda0|/y. Smooth nonzero endpoint Jacobians preserve the factor y^{3/2}. Contributions with carrier bounded a fixed distance below b are holomorphic and bounded near b, by their strictly smaller type.

The assertions for y<0 follow by conjugation of the real coefficients. We use only y>0 in the final lower.

## 3. The full radial operator on these blocks

This section proves the needed estimate through EVERY radial index. Let P_t S_l'=t^{l+1}S_l', 0<t<1. The exact identity is
\[
 P_t F(w)=t^2F(tw)+t^2(1-t^2)\sum_{j\ge1}
 \frac{(-1)^j}{4^j j!(j-1)!}\int_0^1
 u^{3/2}[(1-u)(1-t^2u)]^{j-1}F^{(2j)}(tuw)du.          \tag{B7}
\]
We record its proof so it is not an imported asymptotic premise. The operator L=(1+w^2)D^2+4wD+2 has L S_l'=l(l+1)S_l' and Lw^N=(N+1)(N+2)w^N+N(N-1)w^{N-2}. Finite triangular interpolation therefore gives the Taylor coefficient across j lower steps as N!/(N-2j)! times the divided difference of t^{l+1} at the nodes (n+2h+1)(n+2h+2), h=0,...,j. Their pairwise difference is 4(h-k)(n+h+k+3/2). The barycentric expression is
\[
 \frac{t^{n+2}}{4^j j!}\sum_{h=0}^j(-1)^{j-h}\binom jh t^{2h}
             \frac{n+2h+3/2}{(n+h+3/2)_{j+1}}.
\]
Split the last ratio into 1/(n+h+5/2)_j+h/(n+h+3/2)_{j+1}; integrate each by its finite beta formula and sum the binomials. The result for j>=1 is
\[
 \frac{(-1)^j t^{n+2}(1-t^2)}{4^j j!(j-1)!}
 \int_0^1 u^{n+3/2}[(1-u)(1-t^2u)]^{j-1}du.
\]
The j=0 term is t^{n+2}. Collecting F^(2j) proves B7 on polynomials. Cauchy's derivative bound on radius 2 gives each absolute summand at most (j/4^j)[(1-u)(1-t^2u)]^{j-1} times the maximum of |F(tuw+h)| for |h|<=2. This summable bound proves B7 for every entire F, normally on compact sets, including its actual finite head.

For the blocks in Section 2, the Borel transform of the entire correction P_t F-t^2F(tw), at an endpoint scaled to b, is
\[
 O(y^{3/2}H_{d,k}(y))+O(1).                          \tag{B8}
\]
This is uniform for t in a fixed compact subinterval of (0,1), with an additional carrier loss if t is below its maximal value. To check the infinite j sum in B8, split u at 1/2. On u>=1/2 use B5 after the scaling tu. The nonpolynomial term is (tu)^{-1}(zeta/(tu))^{2j} BF(zeta/(tu)). Since zeta/(tu) is in a fixed compact set, its prefactor grows only geometrically in j. The finite subtraction in B5 also grows only geometrically times a polynomial in j: for a fixed A>type(F), m!|[w^m]F|<=C A^m. Its sum with 1/(4^j j!(j-1)!) is normally convergent and bounded near b. For the nonpolynomial terms the COMPLETE remaining j majorant is sum C^{2j}/(4^j j!(j-1)!), since the kernel factors are <=1. Section 2 gives the gain y^{3/2} upon integrating the carrier loss b(1-u). Thus no fixed-j estimate is extrapolated to the tail.

On u<=1/2 the potentially singular pieces of B5 must NOT be separated. Choose gamma<A<2gamma, where gamma is F's unscaled maximal carrier. Its coefficients give |F^(2j)(x)|<=C A^{2j}exp(A|x|). The exact Laplace integral for the Borel transform at Re zeta=b then converges with margin b-A t/2>0, uniformly in this half interval when gamma t<=b. It bounds the whole scaled derivative by C A^{2j}. The same factorial j majorant is summable. This proves the bounded remote contribution and justifies passage from the identity first valid at large |zeta| to the exterior path. These checks also cover k=1 and all finite reflected combinations.

The actual Q has normalized symbol Q_l/alpha^{l+1}=B_l(b)/B_l(a) in A_ent, with constant one. At each fixed cutoff its EXACT eigenvalue identity is
\[
 \mathcal QF=P_\alpha F+\int_0^T e^s k_Q(s)P_{\alpha e^{-s}}F\,ds+E_TF.       \tag{B9}
\]
Every actual low Q_l is included in epsilon_l and hence E_T. B7 and its compact majorant justify the integral. For a multiplier bounded by M rho^{l+1}, its complete divided differences satisfy
\[
 |\Delta_{n,j}|\le\frac{M\rho^{n+2}(1+\rho^2)^j}{(4n+10)^j j!}.
\]
This follows directly by the barycentric formula and node separation >=(4n+10)|h-k|. Inserting an arbitrary factorial coefficient rate A>gamma proves that its entire output has type <=rho gamma, after letting A decrease to gamma. Consequently E_TF has type at most alpha e^{-T}gamma<b. Its Borel transform is holomorphic and bounded near b. This uses every j and every low mode.

Combine B8, B9 and the endpoint integration estimate of Section 2. If D_alpha F=alpha^2 F(alpha w), then
\[
 \mathcal B((\mathcal Q-D_\alpha)F)(b+iy)
       =O(y^{3/2}H_{d,k}(y))+O(1).                   \tag{B10}
\]
Also B(QF)=O(H_{d,k})+O(1). For the integral in B9, its dilation term gains y^{3/2}; its correction is bounded by B8 and cannot be larger. Remote parameter intervals have smaller carrier, as proved in Section 2. These formulas retain the full spectral and scalar remainders. They extend to a comparison-kernel integral times a radiation block, by its same normal bounds on a compact product of parameter intervals. Thus they apply to the actual E_a in N21, not just a single artificially chosen common carrier.

## 4. The actual leading coefficients and their cancellation

Let v_{r,n}=[w^n]V_r^1 and t_{r,n}=[w^n]T_r^1. We derive the necessary leading data from the explicit formulas, including the coefficient that remains after cancellation.

K5--K8, or their first two moments, give
\[
 j_n(r)=\frac{r^n}{(2n+1)!!}\left(1-\frac{r^2}{4n}+O(n^{-2})\right),\quad
 y_n(r)=-\frac{(2n-1)!!}{r^{n+1}}\left(1+\frac{r^2}{4n}+O(n^{-2})\right).
\]
The differentiated formula lambda_n^0=-(n+1)/r+r/(2n)+O(n^{-2}) follows from the exact adjacent-degree recurrence, not differentiation of an arbitrary O term. In particular its difference at n+2s is O(s+1), uniformly for every s. The full factorial ratios control all parity tails.

In N10 for v_{n+2} the unique leading term is -P_n u_n^0. Indeed phi_n^0/u_n^0=O(n^{-2}), theta_{n+2}/theta_n=O(n^{-4}), and u_{n+2}/u_n=O(n^{-2}); inserting these into each of its five displayed terms bounds every other term by O(n^{-2}) relative to -P_n u_n. Also Q_{n+2}/Q_n=c(1+O(n^{-2})). Thus, at both actual radii,
\[
 V_{n+2}^{[1]}(r)=\frac{(a/r)^2,2\kappa_n\theta_n U_n^0(r)}{1-c}
                                      (1+O(n^{-2})).   \tag{B11}
\]
The added transport theta_{n+2}(r)u_{n+2} has relative order O(n^{-7}); at a it vanishes identically. This also gives V_{n+2}/V_n=gamma_r^2 b^4/(64n^6)(1+O(1/n)) and positivity in all sufficiently high degrees.

For N15a, its first lambda-tail term is (8n/r+O(1))V_{n+2}; the entire rest has an O(1) bound in this normalization by the six-power ratio and the uniform O(s+1) lambda difference. At a every sigma term is exponentially smaller. At b the diagonal sigma term, divided by V_{n+2}(b), is
\[
 -\frac{2(1-c)(2n+1)^2}{cb}+O(1),
\]
because sigma_n(b)/theta_n=(2n+1)/b(1+O(n^{-2})). The 1/n terms in j_n(b)y_n(b) cancel, which is essential to the bounded O(1) remainder here. The plane term and all other sigma-tail terms have size O(1) in this normalization: for the plane term j_n/U_n=O(n^{-2}); in the tail use U_{n+2}/U_n=O(n^{-2}) and sigma_{n+2}/sigma_n=O(n^{-4}). Hence the two complete ratios are
\[
 \frac{t_{b,n}}{(n+2)(n+1)v_{b,n+2}}
 =-\frac{2(1-c)}{cb}+\frac{2}{cbn}+O(n^{-2}),\qquad
 \frac{t_{a,n}}{(n+2)(n+1)v_{a,n+2}}=\frac{2}{an}+O(n^{-2}).  \tag{B12}
\]
To verify the conversion, all angular shells after s=0 have relative O(n^{-5}), also for T after its polynomial weights. This follows from the exact K15 weights and the n^{-6} two-step ratio, with a summable majorant sum_{s>=1}(C/n^5)^s(1+2s)^D/s!. The exact leading-coefficient ratio L_n/L_{n+2}= (n+1)(n+2)/((2n+1)(2n+3)) converts the TWO retained terms at b into
\[
 -\frac{2(1-c)}{cb}\frac{2n+1}{2n+3}
       +\frac{8n}{b(2n+1)(2n+3)}+O(n^{-2}).
\]
Its 1/n coefficient is 2/(cb). Also alpha^n v_{a,n+2}/v_{b,n+2}=alpha^{-3}(1+O(1/n)), from the exact transport and those same shell bounds.

Let A(w)=(V_b^1)''(w). Its maximal-scale part in K17 has tau=b^3/4 and scalar polynomial degree FIVE, with leading coefficient
\[
 h=\frac{\pi a^4}{b^5(1-c)^2}>0.                     \tag{B13}
\]
Here is a normalization check independent of logarithmic estimates. U_l^0(r) has leading coefficient C_r gamma_r^l/(2l-3)!! with C_r=a^2/(2b^3r(1-c)). Insert it into B11 and theta_{l-2}~b^{2l-3}/((2l-3)!!(2l-5)!!). Relative to (b^4/r)^l/((2l+1)!!)^3 the leading polynomial is 128a^4 l^{10}/(b^{10}r(1-c)^2). Multiplying by L_l leaves, in the gamma core K17, leading coefficient 16pi a^4 l^9/(b^{10}r(1-c)^2). Two derivatives divide the shifted gamma factors by (n+3/2)^2(n+5/2)^2 and multiply by tau_r^2. The resulting coefficient is pi a^4/(b^2 r^3(1-c)^2) times n^5. At r=b this is B13. All other geometric scales are strictly smaller; K13--K17 prove that the maximal normalized sequence has an actual A_ent representation, not just this leading approximation.

Define W1 exactly as N21's model:
\[
 W_1(z)=\frac{-2(V_b^1)''(z)-a^2T_b^1(z)/(b(1-c))}{A_b}
                 +\frac{a T_a^1(\alpha z)}{(1-c)A_a}.
\]
Then B12 proves that its maximal-scale symbol has degree FOUR and leading coefficient h kappa, where
\[
 \kappa=\frac{2}{1-c}\left(-\frac1{A_b}+\frac{\alpha^{-3}}{A_a}\right)<0.       \tag{B14}
\]
The degree-five term cancels exactly. The negative degree-four coefficient includes both radii; discarding the inner term would change it. K4 uniqueness ensures that the scalar polynomial parts have exactly the degrees just deduced. B14 is not being used alone as a lower for Psi1.

## 5. The complete remainder has a smaller algebraic prefactor on this path

The comparison functions have the exact finite-kernel representations established by K13--K16. Their largest-carrier polynomial parts give
\[
 U_r''(w)=\ell_r\gamma_r^2 w e^{\gamma_rw}
                  +d_r e^{\gamma_rw}+\text{full kernel and smaller-type terms},
\]
\[
 D_a(w)=e_a e^{\beta w}+\text{full kernel and smaller-type terms},\quad
 D_b(w)=-2w e^{bw}+e_b e^{bw}+\text{full kernel and smaller-type terms},       \tag{B15}
\]
where ell_r=a^2/(br^2(1-c)); the constants d_r,e_r are fixed, not free. To check the degrees without assuming B15, the leading U spectral coefficient just computed gives n!u_{r,n}=C_r(2n-1)gamma_r^n(1+O(1/n)), and hence the displayed w coefficient after two derivatives. In D, the lambda parity tail is O(U_n/n), so its normalized Taylor degree is at most zero. The plane term at b has n! coefficient -(2n+1)b^{n-1}(1+O(1/n)); at a it has the strictly smaller carrier a=c beta. This gives exactly the w coefficient -2 and the stated maximal polynomial degrees. Each remainder in B15 means its exact K1 integral and exact cutoff remainder, plus the other positive carrier and finite corrections. None is declared zero.

Keep N21 literally:
\[
 R_1=E_b^1-\mathcal Q E_a^1-(\mathcal Q-D_\alpha)L_a^1,\qquad
 \Psi_1=M_1+R_1,
\]
where all definitions are those in the task. Each product in E_b consists of a comparison expression whose largest polynomial part is constant, times A(-w) or T_b(-w), of radiation degree at most five. By Sections 1--2 and B15 its Borel transform at b+iy is O(H_5(y)). The reflected terms have negative carrier and are bounded near b; the same is true of all genuinely smaller comparison carriers and their exact cutoff errors.

After inner dilation, the largest radiation scale is alpha tau_a=tau and the derivative normalization differs only by fixed constants. The same argument and B9--B10 give B(Q E_a)=O(H_5(y)). Every comparison-kernel and radial-kernel integral is retained and bounded by Section 2 on its whole parameter interval. Finally L_a is a fixed w factor times T_a, with degree at most four at the largest scale. Thus B10 bounds its FULL Q-D_alpha contribution by O(y^{3/2}H_{4,1}(y))+O(1)=O(y^{1/2}H_5(y))+O(1). We have proved for the complete actual N21 remainder
\[
 \boxed{\ |\mathcal B R_1(b+iy)|\le C H_5(y)\quad(0<y<y_0).\ }           \tag{B16}
\]
This bound is not inferred from an order-three upper bound alone. It uses the explicit source's analytic kernels proved through all angular/parity operations, and the full spectral B7--B10. In particular R1 has not been put in the E7 class.

## 6. Auxiliary main theorem: signed lower for COMPLETE Psi1

Set tau=b^3/4, delta=iy, lambda=sqrt(-tau/delta) in the right half-plane. Then the candidate theorem is
\[
 \boxed{\ \mathcal B\Psi_1(b+iy)
 =\frac{h\kappa}{2\sqrt\pi}\,\delta^{-2}\lambda^{7/2}e^{2\lambda}
                       (1+O(y^{1/2}))\quad(y\downarrow0).\ }            \tag{B17}
\]

Proof. B3, B4 and B14 give the positive-carrier part of B(e^{bw}W1(-w)) as (h kappa/(2sqrt(pi)))delta^{-1}lambda^{5/2}e^{2lambda}(1+O(1/|lambda|)). Apply -partial_delta for its factor w. The leading derivative is delta^{-2}lambda^{7/2}e^{2lambda}; all other differentiated terms are relatively O(1/|lambda|). Uniform analyticity on a slightly larger fixed sector justifies differentiating the remainder. The reflected part of M1 is bounded near b. Therefore BM1 has exactly the right side of B17. Its magnitude is comparable to H5(y)/y. B16 bounds the COMPLETE remaining R1 by C H5(y), so its relative size is O(y). It cannot cancel this signed complex leading coefficient. This proves B17 for the full N18 function.

In particular
\[
 \log|\mathcal B\Psi_1(b+iy)|=\sqrt{\frac{b^3}{2y}}+O(\log(2/y)).           \tag{B18}
\]
This path lies in |zeta|>b; no continuation across a cut is assumed. Both reflections, every angular and radial degree, all prescribed shifts and all finite heads were included in the identities and error bounds.

Now let E be ANY entire function with the retained whole-error envelope
\[
 n!|[w^n]E|\le C b^n(n+1)^D e^{K n^{1/7}}\quad(n\ge0).                  \tag{B19}
\]
Its complete Borel series satisfies log max(1,|BE(b+iy)|)<=C' y^{-1/3}. Indeed put a0=log(|b+iy|/b), comparable to y^2. The supremum of Kx^{1/7}-a0 x/2 is O(a0^{-1/6}); the remaining sum (n+1)^D e^{-a0 n/2} is O(a0^{-D-1}). This bounds the ENTIRE series, including its finite head. B18 therefore gives |BE/BPsi1|->0 and B(Psi1+E) unbounded at b.

The coefficient bounds in K13--K17, products, and the complete divided-difference bound show type(Psi1)<=b. B19 gives the same for E. If the factorial coefficient limsup of Psi1+E were less than b, its Borel series would converge in a neighborhood of b, contradicting this unboundedness. Hence
\[
 \limsup_{n\to\infty}\bigl(n!|[w^n](\Psi_1+E)|\bigr)^{1/n}=b.
\]
This equals the exponential type by Cauchy's bound at radius n/(b+epsilon) and the reverse exponential-series estimate. Psi1 and the actual retained error are even, so their nonzero limsup is realized along even degrees. Thus the lower survives the WHOLE E7 envelope, not only a selected term of that error. The assertion is universal for B19; it does not use an unexamined existence or inverse certificate for the underlying actual recurrence.

## 7. Adverse tests and exact scope

The staged all-orders example is excluded by K1, not by its author label: its alternating flat moment has a generating function singular at -1, whereas every positive-interval K1 representation plus exponential error is holomorphic there. Its nonalternating flat moment also cannot have an analytic zero germ with every fixed cutoff error, since its explicit exp(-3sqrt(n)) lower violates such an error. Thus it cannot replace the actual normalized symbols proved in PROOF_KERNELS.md. Similarly no arbitrary R=-M assignment satisfies B15 and K13--K17 with the actual scales and polynomial degrees.

The exact telescopes in PROOF_TELESCOPES.md are independent sign tests. Their two-wall nature does not permit radial differentiation of endpoint identities; this tempting alternative was rejected and preserved. The present proof instead controls the actual differentiated N15a coefficients.

The new claim is an author candidate for the EXPLICIT source and all errors satisfying B19. Root must independently check the integer Y tail, uniform shift-kernel cutoff estimates, the complete radial Borel bound, and the surviving coefficient. No verifier was called. Applying the universal error statement to a specific unreduced actual solution also requires that solution and its N2 error identity; the old M02 inverse certificate is not newly certified by this proof. Even the positive-type conclusion only obstructs the designated auxiliary compatibility construction. It does not settle either unchanged original physical alternative.
