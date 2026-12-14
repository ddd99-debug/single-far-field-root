# Near-exponential growth does not restore the marked radial end

## Statement

Fix \(k>0\), a real unit direction \(d\) taken as third axis, and the incident plane \(p=e^{ikd\cdot Z}\) with coefficient one. Let \(\Psi:[1,\infty)\to [1,\infty)\) be any nondecreasing function tending to infinity, however slowly. We construct a smooth compactly supported complex density \(\mu_+\) in real three-space, with \(\mu_-=\overline{\mu_+}\), and use
\[
 S_\epsilon=\int e^{\epsilon ik r_y} r_y^{-1}\,d\mu_\epsilon(y),\qquad
 U_\epsilon=e^{\epsilon ik Z_3}-S_\epsilon,\qquad
 r_y^2=(Z-y)^2,\qquad \epsilon\in\{1,-1\}.
\]
The positive real roots are used for the real experiment. All complex squares are bilinear. The outgoing part \(-S_+\) has a nonzero FF4 pattern \(F\), meaning the coefficient of \(e^{ikr}/(4\pi r)\). It satisfies the exact optical identity and the following estimate for the orthonormal spherical harmonic coefficients in the frame of \(d\):
\[
 \Im F(d)=\frac{k}{16\pi^2}\|F\|_{L^2(S^2)}^2,\qquad
 |F_{Nj}|\le C_\delta\,\delta^N\frac{N!}{(N+|j|)!}\quad(\delta>0).
                                                                    \tag{1}
\]

Write \(q=y_1+i y_2,\ \bar q=y_1-i y_2,\ z=y_3\), and use complex points
\[
 Z_1-iZ_2=t^2,\quad Z_1+iZ_2=b-u^2,\quad Z_3=tu,\quad
 T=\epsilon ikt,\quad \zeta=u/T .
\]
Initially \(b\) is near a large positive real \(b_0\), to the right of the full projected source, and \(\zeta\) near zero. Take
\[
 G=b-q-2\epsilon ik z\zeta-k^2\bar q\,\zeta^2,\quad
 r_y=t\sqrt{G-k^2(z^2-(b-q)\bar q)/T^2}.
\]
The leading root uses the branch positive at \(y=0,\ b=b_0,\ \zeta=0\). The other marking over the same physical target is obtained by replacing \(T,u\) by \(-T,-u\).

For **both signs**, at fixed \(u\), the germs
\[
   \mathcal F_\epsilon(\lambda,b,u)
           =\sum_{n\ge0} n!\,[T^n]S_\epsilon(T,b,u)\lambda^{-n-1}
\]
at large \(\lambda\) continue along all finite piecewise smooth \(\lambda\)-paths avoiding \(0,\pm\sqrt b\), with a margin in the initial \(b\)-disk about each fixed initial parameter and entire dependence on \(u\). Locally along every such continued chart,
\[
       |\mathcal F_\epsilon(\lambda,b,u)|
          \le C\exp\!\big(C(1+|u|)\Psi(1+|u|)\big).                    \tag{2}
\]
Nevertheless, at least one continued plus transform has **no finite exponential type** in \(u\).

For both signs, the real-source integrals
\[
 \mathcal L_\epsilon(b,\zeta)
       =\int\frac{\cosh\sqrt{k^2\bar q\,G}}{\sqrt G}\,d\mu_\epsilon(y)
                                                                      \tag{3}
\]
have every individual jet \(\partial_\zeta^j\mathcal L_\epsilon(b,0)\) continuable along every offset path avoiding zero. The plus integral has **no joint holomorphic continuation** along the real path of offsets \(b_0\) down to \(1\) at zero tilt. Nor does the full marked radial correction continue along that path with compactwise bounds \(|S_+|\le C e^{M |T|}\) on joint offset and tilt neighborhoods at high radii.

Thus (1), the full path information for the fixed-height transforms, the individual tilt tests and (2) do not suffice for joint continuation. This tests a growth inference in a compact-source class. The construction imposes neither an escaping zero graph nor a physical Dirichlet wall. It is not a counterexample to uniqueness for sound-soft obstacles.

## Proof

### Choice of orders and a real-space source

Let \(m\) range over all sufficiently large positive multiples of four. Put
\[
   L_m=\sqrt{\min(\log m,\log\Psi(\sqrt m))},\qquad
   l=l_m=4\left\lfloor\frac{m}{4L_m}\right\rfloor,\qquad n=n_m=m-l .
\]
Discard the initial part so that both \(l,n\) are positive. Then \(l/m\to0,\ l\to\infty\) and \(l\log(m)/m\to\infty\). For every fixed \(D>0\),
\[
 R_m=\exp(Dm/l)=m^{o(1)},\qquad R_m\le\Psi(\sqrt m)
                    \quad\text{eventually}.                           \tag{4}
\]
This follows from \(m/l\le 2L_m\) eventually and \(L_m^2\le\log\Psi(\sqrt m)\).

Use \(\partial_q=(\partial_{y_1}-i\partial_{y_2})/2\), and let \((1/2)_m=\prod_{a=0}^{m-1}(1/2+a)\). On functions holomorphic on a sufficiently large complex polydisk in the independent variables \(q,\bar q,z\), consider
\[
 {\cal A}_+(f)=-\frac{i}{2k}f(0)+
       \beta\sum_m \frac{\partial_q^{n_m}\partial_z^{l_m} f(0)}
                           {(1/2)_m (2k)^{l_m}},                       \tag{5}
\]
where \(\beta>0\) will be fixed below. Conjugating this functional on real arguments gives \(\mathcal A_-\) with \(i/(2k)\) and \(\partial_{\bar q}\) in place of the first coefficient and derivative. The two functionals have normally convergent series on such data by Cauchy, since \(n!l!\le m!\) and \(m!/(1/2)_m=O(\sqrt m)\) by the factorial formula or Stirling's estimate.

For real \(x\) outside a sufficiently large ball apply (5) to \(e^{ik|x-y|}/|x-y|\) as a function of \(y\). This gives a smooth outgoing Helmholtz field \(S_+\) there. Indeed for \(|x|\) large this kernel is holomorphic on any one fixed sufficiently large source polydisk, by expanding the square root about \(|x|\), with its differentiated far expansion uniform there. Thus the summation works also with fixed spatial derivatives, locally and at infinity. Cut off this field smoothly to zero on an inner ball using a cutoff equal to one outside a still larger ball. For the resulting smooth field \(S_+^0\) put
\[
               d\mu_+=(-\Delta-k^2)S_+^0\,dy/(4\pi).
\]
This is a smooth compact source giving the cut-off field by outgoing uniqueness. Moreover for every homogeneous Helmholtz test \(f(y)\) on that ball with holomorphic extension to a sufficiently large polydisk for (5), its integral against this density is \(\mathcal A_+(f)\). Indeed integrate by parts on an enclosing sphere to express the integral by the boundary traces of \(S_+^0,f\). Insert the convergent expansion of \(S_+\) there. For each point kernel the same expression is evaluation of \(f\) at the point by Green's formula with the factor \(4\pi\), and differentiation at zero gives exactly the terms of (5). Take the enclosing sphere large enough from the outset and require the test on its closed ball with a margin. Conjugation gives the same fact for the other sign. In all uses below \(b_0\) can be taken as large as needed after the fixed spheres have been chosen.

### Angular data

In FF4, \(F=-4\pi\mathcal A_+(e^{-ik\omega\cdot y})\). Write \(F=2\pi i/k+\beta W\). Each term of \(W\) is a nonzero constant times
\((\omega_1-i\omega_2)^n\omega_3^l\). Its sup norm is at most \(C^{m+1}/m!\). All terms with the same \(n\) have the same real sign at \(\omega_2=0,\ \omega_1,\omega_3>0\) because \(m,n,l\) are multiples of four. Hence \(W\ne0,\ W(d)=0,\ \int W=0\). The constant alone has forward imaginary part \(2\pi/k\) and optical right side \(\pi/k\). Choose \(\beta>0\) with
\(\beta^2 k\|W\|_2^2/(16\pi^2)=\pi/k\).

A term of order \(m\) contributes only for \(|j|=n,\ N\le m\) by angular weight and the polynomial degree. After multiplying by \((N+|j|)!/N!\) each such coefficient is bounded by \(C^{m+1}(2m)^n/m!\le C_1^{m+1} m^{-l}\), which decreases faster than every geometric sequence by the choice of \(l\). Sum from \(m\ge N\), including the constant separately. This proves (1).

### All individual tilt tests and a failure of the joint test

For \(\Phi(Y,G)=\cosh\sqrt{YG}/\sqrt G\) one has \(4\Phi_{YG}=\Phi\) directly by the series. Thus the kernel of (3) solves Helmholtz in \(y\). In fact \(4\partial_q\partial_{\bar q}+\partial_z^2\) applied to it cancels the two terms in \(\zeta^2\Phi_{GG}\) and leaves \(-4k^2\Phi_{YG}\). In the initial chart this test satisfies the requirements for (5). Since at \(\bar q=0\) the kernel is just \((b-q-2ikz\zeta)^{-1/2}\) for the plus sign, we have exactly
\[
 \mathcal L_+(b,\zeta)= b^{-1/2}\left(-\frac{i}{2k}
                          +\beta\sum_m b^{-m}\zeta^{l_m}\right).       \tag{6}
\]
The fixed-tilt derivatives at zero use only finitely many terms. The minus kernel also costs at least \(\zeta^{l_m}\) for the indicated \(z\)-derivatives, and every individual derivative at \(q=\bar q=z=0\) is holomorphic in \(b\) on the square-root cover off zero. Thus the assertion for individual jets holds for both signs.

For \(|b|>1\) the series (6) converges normally for all bounded \(\zeta\). For each \(j\) its \(j\)-th Taylor coefficient at zero has an unambiguous continuation along the positive segment down to any positive \(b\). At a fixed \(0<b<1\) these coefficients cannot define a series of positive radius. Indeed for \(j=l_m\) the absolute coefficient is at least \(\beta b^{-m-1/2}\) by positivity and \(m/l_m\to\infty\). A joint continuation through \(b=1\) from above would also give this positive radius slightly below one, a contradiction.

Here is a direct check of the radial assertion without relying on any continuation theorem. Put \(X=T^2,\ D=\partial_\zeta^2\) and
\[
 C=t\int\cos(k r_y)r_y^{-1}d\mu_+(y),\qquad C_j=[X^j]C.
\]
The field is even in \(T\) at fixed tilt. Coefficients are at fixed \((b,\zeta)\). In the initial chart
\[
                 \mathcal L_+= C_0+2\sum_{h\ge1} (-1)^h D^h C_{2h}.     \tag{7}
\]
For a proof, at one source put \(B=-k^2\bar q,\ H=-k^2(z^2-(b-q)\bar q)\). Then \(G_{\zeta\zeta}=2B,\ G_\zeta^2=4(BG+H)\). The function
\(\Phi((X-B)/(1-Bv),G+vH)\) has \(v\)-derivative equal to \(D\) applied to its \(X\)-derivative, by \(4\Phi_{YG}=\Phi,\ Y\Phi_Y=G\Phi_G+\Phi/2\). Expand at \(v=0\) and set \(v=1/X\), valid uniformly for large \(|X|\). Thus if
\(B_n=[Y^n]\int\Phi(Y+k^2\bar q,G)d\mu_+\),
then
\(C=\sum_{n\ge0}(X+D/X)^n B_n\).
The starting estimate \(|B_n|\le C_0' A^n/(n!)^2\) on compact base charts follows by Cauchy at radius of order \(n^2\) from the square-root exponential bound in \(Y\). The expanded term indexed by \(n=j+l\) with \(l\) angular second derivatives on a smaller disk is bounded by
\(C_0'(A|X|)^j/(j!)^2\cdot(4A/(r^2|X|))^l\) for a fixed tilt margin \(r\). The constant coefficient of the polynomial in \(Y=X+D/X\) expressing \(X^m+(D/X)^m\) is zero for odd \(m\) and \(2(-D)^{m/2}\) for positive even \(m\), by the recurrence with first terms \(2,Y\). Grouping opposite powers therefore gives (7), with the Laurent constant used once. For the infinite rearrangement the terms coming from \(B_{2s}\) in (7) have total absolute bound \(C^{s+1}(2s)!/((2s)!)^2\) by the binomial formula and Cauchy on a smaller tilt disk. Under the stated radial continuation \(C\) would continue, being the difference of the two marked corrections multiplied by \(t/2\). Its nonnegative coefficients on compact base sets would still satisfy \(|C_j|\le C A^j/(j!)^2\) by Cauchy and the radial growth bound. Then (7) would give joint continuation of (6). This is impossible.


### Continuation and upper bound at fixed height

For a point source variable \(y\) let \(K_y=e^{\epsilon ikr_y}/r_y\) and \(\rho=\sqrt{b-q}\) on the initial sheet. At fixed \(u\) and with \(q,\bar q\) independently in small disks, \(z\) arbitrary complex, one has
\[
             K_y=e^{T\rho}\sum_{j\ge1} a_j T^{-j},\qquad
 |a_j|\le C e^{C R} R^j,\quad R=C_0(1+|u|)(1+|z|).
\]
Indeed \((r_y/t)^2=b-q-2\epsilon ik uz/T-k^2(z^2-(b-q-u^2)\bar q)/T^2\). On and outside the indicated large circle the difference of the root from \(\rho\) is \(O((1+|u|)(1+|z|)/|T|)\), with \(C_0\) chosen to keep the root separated from zero. Cauchy after factoring out the exponential gives the assertion. Coefficients are holomorphic in the small transverse source variables, entire in \(u,z\). The factorial transform of the elementary summand is
\[
  \mathcal B[T^{-j}e^{T\rho}](\lambda)
     =\frac1{(j-1)!}\int_0^\rho\frac{(\rho-w)^{j-1}}{\lambda-w}\,dw .
\]
This follows by expanding at large \(\lambda\) and evaluating the elementary beta integral.

Fix a path as in the statement. Shrink the \(b\)-neighborhood and transverse source disks so \(0,\rho\) avoid the path with a margin. Polynomial division of the numerator about \(w=\lambda\) leaves only the logarithm \(\log\lambda-\log(\lambda-\rho)\) with coefficient \((\rho-\lambda)^{j-1}\) inside the factorial factor. The continued elementary transforms on compact path charts are bounded by \(C^{j+1}/(j-1)!\), since the remaining polynomial terms and their integrals grow at most geometrically there by the binomial formula. By the estimate for \(a_j\), summing gives joint holomorphy with a bound
\[
        C\exp(C(1+|u|)(1+|z|))
\]
for the transformed point kernel. In particular the \(z\)-radius here is arbitrary.

In the initial germ at large \(\lambda\), we may apply (5) or its conjugate version to this transformed point kernel. To justify the identification, first keep \(u\) bounded. For sufficiently large \(b_0\) the preceding estimates also work initially on any preassigned fixed source polydisk containing the enclosing sphere with a margin, with new constants. The factorial series at infinity converges normally there, by the elementary transforms or Cauchy at circle radii of order the index on the uniformly exponentially bounded point kernel. The kernel solves Helmholtz in \(y\) before and after coefficient extraction. Hence Green's formula for (5) and interchange with the compact integral identify the transform. This is an equality of germs and extends as the bounded \(u\)-disk grows.

On any of the compact continued charts, take the Cauchy radii in \(q\) or \(\bar q\) fixed sufficiently small and the \(z\)-radius \(R_m\) of (4). The resulting absolute bound on each summand of order \(m\) in the transformed (5), including its normalization, is
\[
      C_1^m R_m^{-l_m}\exp\!\big(C(1+|u|)(1+R_m)\big),
\]
where \(C_1,C\) are independent of \(D\). This follows using \(n!l!/(1/2)_m=O(\sqrt m)\). Choose \(D>\log C_1+1\), so the first factor is at most \(e^{-m}\). With \(r=1+|u|\), the terms \(m>r^2\) are bounded by \(e^{-m/2}\) for all sufficiently large \(m\) since \(R_m=m^{o(1)}\). For \(m\le r^2\), \(R_m\le\Psi(r)\) except for finitely many indices by (4) and monotonicity. The finite exceptions and the monopole are of finite exponential type. This proves normal convergence, the claimed continuations, and (2).

### Loss of finite exponential type

Fix \(b=b_0\ge1\) real and \(\lambda_0=\sqrt{b+1/8}\). Use the ray from positive infinity to \(\lambda_0\) and the negative ray from negative infinity to \(-\lambda_0\), both starting in the original germ at infinity. In the preceding calculation we may take the small source disks so that \(|\rho|<\lambda_0\) with a margin. Thus for each individual point term the original factorial series in \(\lambda^{-1}\) is valid at both values, with normal convergence for bounded \(u,z\). This follows also from the geometric expansion of the elementary integral, uniformly since \(|w|\le|\rho|\) on the straight segment. The series of source derivatives of these transformed kernels converges normally by the preceding argument. Take
\[
     A(u)=\frac{\mathcal F_+(\lambda_0,b,u)
                  -\mathcal F_+(-\lambda_0,b,u)}{2ik}.
\]
For the plus derivatives set \(\bar q=0\). Before taking the transform the kernel divided by \(ik\) becomes
\[
        \sum_{j\ge0} \frac{T^{j-1}}{j!}
                  (b-q-2iku z/T-k^2 z^2/T^2)^{(j-1)/2}.
\]
This expansion is normally convergent on each sufficiently large fixed circle on the indicated source and height compacts.

For a positive multiple \(l\) of four, the monopole has zero \(u^l\) coefficient. A term of (5) can contribute to this coefficient only for \(l_m\ge l\), taking \(l\) factors of \(u z/T\) and \((l_m-l)/2\) factors of \(z^2/T^2\). Its resulting power is \(T^{j-1-l_m}\). Only even nonnegative powers survive the factorial transform and the difference at the opposite \(\lambda\)'s. Hence \(j=2N+1\), so the exponent in parentheses is an integer \(N\ge0\). Every retained coefficient is nonnegative, since \(n_m,l,(l_m-l)/2\) are even and \(i^l=1\). The factor two from the difference cancels the averaging factor. These computations can first be done for each derivative and fixed Laurent index, where the selected \(j\) is unique, then summed by the convergence just proved.

In particular take \(l=l_m\) and \(N=\lceil(2b+1)m\rceil\) for this summand. Retaining just this term gives
\[
   l!\,[u^l]A\ \ge\
    \beta\frac{l!}{(1/2)_m}\frac{(2N-l)!}{(2N+1)!}
             \frac{N!}{(N-m)!}\,b^{N-m}\lambda_0^{-2N-1+l}.
\]
Indeed here the \(q,z\) derivatives of the polynomial supply the falling factorial of length \(m\) and the factor \((2k)^l\) which cancels in (5). We have
\[
 \frac{m!}{(1/2)_m}\ge1,\qquad
 \binom Nm\ge (N/m)^m\ge(2b)^m,\qquad
 b^N\lambda_0^{-2N}\ge e^{-N/(8b)}\ge e^{-m/2}.
\]
The last bound uses \(N\le(2b+2)m\). Also
\(l!(2N-l)!/(2N+1)!\ge l!/(2N+1)^{l+1}=e^{-o(m)}\)
by Stirling and \(l/m\to0\), while \(\lambda_0^{l-1}\ge1\).
Thus \(l!\,[u^l]A\ge e^{c m}\) for some \(c>0\) and all sufficiently large indices. Finite exponential type of both branches would give at most \(C^{l+1}\) by Cauchy at radius \(l\) and Stirling. This contradicts \(l=o(m)\) and completes the proof.
