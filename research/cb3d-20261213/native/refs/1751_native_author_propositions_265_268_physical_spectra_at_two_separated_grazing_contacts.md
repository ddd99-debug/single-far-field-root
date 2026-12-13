# Proposition 265. The frequency representation on a whole support ruling and uniform local sampling

## statement

Let the actual reference wall have a unique supporting point for a real unit normal \(n\), translated to zero. For this proposition assume strictly positive second fundamental form at that point in the sense that the wall lies locally below a strictly quadratic graph. Write \(X=n\cdot x,\ Y=v\cdot x,\ z=u\cdot x\) for a positively oriented orthonormal frame, \(a=X+iY,\ b=X-iY\). The tangent direction \(v\) may vary. Write \(p\) here for a **tangential frequency**, and define, from the true two conormals,
\[
 C_\pm(p)=\int_\Gamma q_\pm(y)\,
       e^{\sqrt{|p|^2-k^2}X_y+i p\cdot y}\,dS_y,\qquad |p|>k .
\]
These are evanescent values of the actual signed layer spectra. For \(\lambda\ge\lambda_0>2k+1,\ \xi\in\mathbb R\), set
\[
 \mu=(\xi^2-k^2)/(4\lambda),\quad
 p=(\lambda-\mu)v-\xi u,\quad
 D_\pm(\lambda,\xi;b)=-\frac{1}{8\pi^2\lambda}\,e^{-b\mu} C_\pm(p).
\]
Take \(b\) in any fixed compact subset of \(\Re b>0\). The true incoming and outgoing germs at \(a=0,z=0\) on the support side, restricted to \(a=it,\ z\) real, are, modulo holomorphic germs of \(t,z,b\), the two integrals of
\[
                D_\pm(\lambda,\xi;b)e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi .
\]
In particular the actual boundary germs there are also, modulo analytic functions, the series
\[
 T_\pm(t,z;b)=\omega\sum_{l\ge N,\ m\in\mathbb Z}
       D_\pm(\omega l,m;b)e^{-i\omega l t+i m z},                      \tag{1}
\]
for any \(1\le\omega\le2\) and large fixed integer \(N\). One may in (1) discard all terms with \(|m|>c_*\omega l\) for any fixed small \(c_*>0\). The series are smooth and periodic on the real torus, analytic away from its origin. Analytic estimates off each fixed neighborhood of the origin and of the local analytic remainders are uniform for \(v,\omega\) and on the specified \(b\)-sets for fixed \(N\). The real absolute coefficient sums tend uniformly to zero as \(N\to\infty\).

## proof

In these coordinates the outgoing and reflected incoming representations are the incident phases minus the layers with densities \(q_\pm\) of Proposition 256. For any source set \(A=a-a_y,\ B=b-b_y,\ Z=z-z_y\) at that source, and \(Q=AB+Z^2\). Both \(\Re A,\Re B\) are positive if \(\Re a,\Re b>0\). At real \(z\) the branch of \(\sqrt Q\) is the one from the real exterior. Indeed \(Q/B=A+Z^2/B\) has positive real part, and the product of the two right half-plane square roots gives the real-end branch. On this domain
\[
 \frac{1}{8\pi^2}\int_{\lambda_0}^\infty\!\int_{\mathbb R}
 e^{-\lambda A-B(\xi^2-k^2)/(4\lambda)+i\xi Z}\frac{d\xi\,d\lambda}{\lambda}
 =\frac{\cos(k\sqrt Q)}{4\pi\sqrt Q}+\mathcal H(A,B,Z)
\]
with \(\mathcal H\) holomorphic for all \(A,Z\) and \(\Re B>0\). To verify it, integrate the Gaussian in \(\xi\), getting the prefactor \(\sqrt{\pi}/(4\pi^2\sqrt B)\) and the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B+k^2 B/(4\lambda))\). Expand the last positive-power exponential in \(1/\lambda\). At order \(j\) the integral of \(\lambda^{-1/2-j}e^{-\lambda s}\) from \(\lambda_0\) is
\[
 \Gamma(1/2-j)s^{j-1/2}
 -\sum_{m\ge0}\frac{(-s)^m\lambda_0^{m+1/2-j}}{m!(m+1/2-j)} .
\]
This follows from the elementary Gaussian integral at \(j=0\) and integration by parts in \(j\). The double series of remainders converges normally on compact sets since the denominators have modulus at least \(1/2\). The first terms sum to the cosine expression using \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\). The missing sine over the radius is entire in \(Q\) for either sign. Integrate over the actual wall. The source exponent is \((\lambda+\mu)X_y+i(\lambda-\mu)Y_y-i\xi z_y\), with \(\lambda+\mu=\sqrt{|p|^2-k^2}\). This proves the integral formula and also gives its holomorphic version with \(e^{-\lambda a}\) in the open side. It uses no second physical incidence.

Here are estimates justifying the boundary operations and sampling. On real frequencies \(C_\pm(p)=O_M((1+|p|)^{-M})\) for every \(M\). Off a small chart around zero there is strict exponential damping. On the chart, parametrized by tangential coordinates \(y_T\), differentiate the exponent in direction \(p/|p|\). Its imaginary part has derivative \(|p|\), and all derivatives of the exponent are \(O_j(|p|)\). Integration by parts arbitrarily many times proves the bound. The same argument permits any fixed number of frequency derivatives. Uniformly for real \(p\) large and \(|h|\le c|p|\) with complex vector \(h\),
\[
             |C_\pm(p+h)|\le C_0 \exp(C_0|\Im h|^2/|p|).             \tag{2}
\]
Use the local square root of \((p+h)\cdot(p+h)-k^2\) with real part at least \(c_0|p|\). The wall obeys \(X_y\le-c_1|y_T|^2\) globally by the support hypotheses. Completing the square proves (2). Consequently \(D\) is rapidly decreasing with its derivatives for \(\lambda\ge\lambda_0\), and for complex shifts of both real arguments of size at most \(\eta\lambda\), \(\eta>0\) sufficiently small, satisfies
\[
          |D|\le C\exp(C\eta^2\lambda-c_2\xi^2/\lambda).               \tag{3}
\]
Indeed the imaginary part of the shifted \(p\) is bounded by \(C\eta(\lambda+\xi^2/\lambda)\), and the change in \(\Re(b\mu)\) costs at most \(C\eta(\xi^2/\lambda+|\xi|+1)\). Absorb the mixed term by a fraction of the Gaussian. The same bound with a polynomial prefactor holds for any fixed derivatives by Cauchy on smaller complex neighborhoods. Take \(\lambda_0\) large if necessary, which changes only analytic terms.

For detail on localization, smooth the lower end of the \(\lambda\) cutoff on a fixed compact interval. This changes the integral by an analytic function because of Gaussian decay in \(\xi\). The resulting spectrum is Schwartz on the real plane. Its inverse integral is analytic off the origin and on \(|(t,z)|\ge r_0>0\) extends to complex balls of a fixed radius there with bound \(C_{r_0}(1+|(t,z)|)^{-4}\). To see this first multiply by \((1+t^2+z^2)^2\) by integrating by parts on the spectrum. The compact \(\lambda\)-transition is bounded on fixed small strips. Above that transition, for center \(w=(t,-z)\), deform the two frequency coordinates by the imaginary vector \(-i\eta\lambda w/|w|\). The damping from the phase is \(e^{-\eta\lambda|w|}\), which dominates (3) for \(\eta\) small depending on \(r_0\), even with small complex changes of \(w\), using the remaining Gaussian for the \(\xi\) term. The finite lower edge swept out by the deformation has bounded integral by the same Gaussian and nonpositive real phase at the center. The deformation is justified on truncated rectangles by Stokes for the holomorphic two-form. On the moving end at \(\lambda\to\infty\) for intermediate shift size \(\eta'\lambda\), the near-zero shift portion \(\eta'\lambda\le M\log\lambda\) admits arbitrary polynomial decay by the same integration by parts on the source chart for \(|\xi|\le C\lambda\), since the imaginary part of the phase derivative remains comparable with \(|p|\), and (3) away from this range is Gaussian. On the rest take \(M\) large and use the phase damping. The \(\xi\)-ends go to zero by the Gaussian at each fixed finite \(\lambda\) truncation. First prove equality at real centers, then use the deformed representation for the local holomorphic extension. Division by \((1+t^2+z^2)^2\) gives the asserted bound.

Periodize this inverse integral with periods \(2\pi/\omega,2\pi\). All noncentral copies sum analytically near zero by the bound just obtained. Fourier integration of the periodization gives the sampled coefficients with factor \(\omega\) in (1), by ordinary Fourier inversion. Removing any remaining finite lower band of longitudinal indices changes it by an analytic function. Removing the indicated off-cone terms changes it by another analytic function by the real Gaussian bound. This proves all assertions, including uniform smallness by real rapid decrease.

# Proposition 266. A uniform nonlinear Fourier estimate at the recentered direction

## statement

Use Proposition 265, with a fixed small cone cutoff \(|m|\le c_*\omega l\) in (1), and \(b\) in a compact subset of \(\Re b>0\). Each tail \(T\) may be for either physical sign. Choose \(F\ge0\) smooth on the tangent unit circle, extended homogeneously of degree one with value zero at the origin. For \(R>0\) write
\[
 G_R(p)=RF(p)/(R+F(p)),\qquad W(p)=\exp(\varepsilon G_R(p)).
\]
Fix an integer \(d_0\ge 5\), and a number \(0<A\le1\). For sufficiently large \(N\) suppose both spectra obey
\[
          |C_\pm(p)|\le A(1+|p|)^{-d_0}W(p)^{-1},\qquad |p|\ge N/8.   \tag{1}
\]
Take \(0<\beta\) sufficiently small with \(\beta N\le1\) and \(0\le\varepsilon\le\beta^2\). Write \(Z_1=e^{-i\omega t}-1,\ Z_2=e^{iz}-1\), and let \(Z^s\) mean any product of \(s\) such factors. For \(j\ge1,\ s\ge0,\ j+s\le c\beta^2 L\) one has
\[
 |[Z^s T_1\cdots T_j]_{L,0}|
 \le (C A)^j(C\beta)^s(1+L)^{-d_0-1}\, W(Pv)^{-1},\qquad
      P=\omega L,\quad 1\le\omega\le2.                               \tag{2}
\]
Brackets denote torus Fourier coefficients in the convention of Proposition 265. The constants are independent of \(A,N,\beta,\varepsilon,R,\omega,v\). The lower bound on \(N\) can depend on \(A\), and the fixed field and the angular cutoff \(F\) are allowed in the constants. The products may also use different \(b\)'s in the same compact set. The output frequency is aligned with \(v\) anew for every estimate.

## proof

We give the analytic interpolation and product estimates in detail. The scalar saturation \(t\mapsto Rt/(R+t)\) is increasing, subadditive and 1-Lipschitz, so uniformly in \(R\),
\[
 |\nabla G_R|\le C,\qquad |\nabla^2 G_R(p)|\le C/|p|.
\]
For the second inequality use \(|\nabla F|^2\le C F/|p|\), following on the circle by nonnegativity and a bounded second derivative. For \(l\ge N\) set \(p_{ln}=(\omega l-(n^2-k^2)/(4\omega l))v-nu\).

Put \(D=(i/\omega)\partial_t\), so its eigenvalue on a series term is \(l\). For \(m\ge0\), the coefficient of \(Z^m D^m T\) at indices \((l,n)\) is a mixed backward difference of order \(m\) of \(l^m[T]_{l,n}\), up to sign. It vanishes for \(l<N\). We claim that for \(l\ge N\) its absolute value is bounded by
\[
 CA(1+l)^{-d_0-1}(C\beta)^m(l+m/\beta^2)^m
 \max_{\mathcal I}\left\{ W(p_{l'n'})^{-1}e^{-c_1(n')^2/l'}\right\},   \tag{3}
\]
where \(\mathcal I\) uses lattice indices in the tail cone and cutoff with \(0\le l-l',n-n'\le m\) (both differences in this interval). An empty maximum means zero. The constants in the Gaussian can be decreased a fixed number of times. For \(m=0\) this follows immediately from (1) and the multiplier in Proposition 265.

Here are details of the gain for \(m>0\). If \(m\ge c_0 l\) with a fixed small \(c_0>0\), the triangle estimate on differences suffices, since \((1+l)/(1+l')\le1+m\) and \(\beta(l+m/\beta^2)\ge m/\beta\). The same estimate works when \(l\le 2N\) since \(\beta l\le2\). For remaining indices with \(|n|\ge c_* \omega l/2\), take \(c_0\) small enough that all contributing \(|n'|\ge c_* \omega l/4\). Retain half the real Gaussian and use the other half \(e^{-c_2 l}\). This pays for \((C\sqrt{m/l})^m\) since \((m/2)\log(l/m)\le c_2 l+C_2 m\) with a fixed \(C_2\). In every case \(\sqrt{m/l}\le \beta+m/(\beta l)\). Thus the sharp cutoff causes no boundary loss. In the remaining case \(m<c_0l,\ |n|<c_*\omega l/2,\ l>2N\), the whole difference rectangle is in the uncut range.

To bound derivatives on this rectangle set \(\alpha=\max(\beta,\sqrt{m/l})\). Work at any real point of the rectangle in the two frequency variables, using the same formula for the symbol without the lattice sampling. Its frequency \(p_0\) has length comparable to \(l\). We first show that within complex displacements \(O(m/\alpha)\) in these variables the continued spectrum satisfies
\[
 |C_\pm(p)|\le CA(1+l)^{-d_0}W(p_0)^{-1} e^{C m}.                      \tag{4}
\]
For clarity, real rapid decay in Proposition 265 and the complex estimate (2) there can be combined to the stronger bound
\[
 |C_\pm(p)|\le CA(1+l)^{-d_0}\exp(C|\Im p|^2/l)
\]
for real part comparable to \(l\) and \(|\Im p|\) a sufficiently small fraction of \(l\), by increasing the lower bound on \(N\). Indeed integration by parts on the wall chart along the real tangential frequency still has denominator comparable to \(l\), the derivatives of the exponent are \(O_j(l)\), and the modulus has the completed-square bound. Use more than \(d_0\) integrations, with the off-chart strict gap retained. This avoids any interpolation loss in polynomial factors.

In these two frequency variables take any real center near the rectangle and restrict to a complex line through it with real unit direction, variable \(\zeta\). The log weight \(\varepsilon G_R(p)\) on the real interval has a real affine tangent with error at most \(C\varepsilon|\zeta|^2/l\), by the derivative bounds and the rational frequency parametrization. Multiply the spectrum by the exponential of that affine function minus \(C\varepsilon\zeta^2/l\), and divide by \(CA(1+l)^{-d_0}\). Its modulus on the real diameter is at most one by (1). On the semicircle of radius \(c_3\alpha l\) it is bounded by \(\exp(C\alpha^2 l)\) using the preceding complex bound and \(\varepsilon\le\alpha^2\). In the inner half disk the harmonic measure of the circular arc is at most \(C|\Im\zeta|/(\alpha l)\), by scaling and odd reflection of the harmonic measure across the interior diameter. Apply the two-constants estimate in both halves. At imaginary displacements at most \(c_4 m/\alpha\) this gives the exponent \(Cm\). Real motions of the center of this size cost at most \(C\varepsilon m/\alpha\) in log weight. Taking the real center at the real part of any proposed complex argument gives (4) for a fixed small radius factor, sufficient for bidisk Cauchy estimates.

On the same bidisk the Gaussian factor in the symbol has bound \(C\exp(-c n^2/l+Cm)\), by absorbing the mixed term and using \((m/\alpha)^2/l\le m\). The \(l^m\) multiplier costs at most \((Cl)^m\). Derivatives of total order \(m\) thus cost at most \(m!(C\alpha/m)^m\le (C\alpha)^m\) times these bounds. Express the differences as unit-step integrals of the derivatives. The weight at the rectangle and at a lattice corner differs by at most \(e^{Cm}\), and the Gaussian comparison costs at most \(e^{Cm}\) upon decreasing its constant. Since \(\alpha l\le\beta(l+m/\beta^2)\), (3) follows.

We next distribute these gains without selecting a distinguished large internal frequency. Apply \(D^s\) to the whole expression on the left of (2), then divide its target coefficient by \(L^s\). Say \(r\) derivatives hit the \(s\) factors of \(Z^s\). There are at most \(\binom{s}{r}s^r\) choices of these derivatives and their assigned factors, all differentiated nonconstant terms being unit monomials or zero. At least \(s-r\) undifferentiated factors remain. Distribute one of these to each derivative hitting a tail. Reserve any extra \(Z\)'s as ordinary trigonometric polynomials. The resulting monomial shifts have size at most \(s\) in each coordinate and total absolute coefficient cost at most \(2^s\). For the \(j\) tails the derivative counts \(m_i\) sum to \(s-r\), with multinomial coefficients, and (3) applies individually.

In every convolution term \(\sum l_i\) is between \(L-s\) and \(L\), and the corresponding maximizing \(l'_i,n'_i\) of (3) satisfy \(|\sum l'_i-L|+|\sum n'_i|\le 4s\). To compare weights use homogeneity **before saturation**. For those indices,
\[
 F(p_{l'_i n'_i})=\omega l'_i F(v)-n'_i\partial_u F(v)
                  +O((1+(n'_i)^2)/l'_i).
\]
Summing, and using subadditivity and monotonicity of saturation, gives
\[
 G_R(Pv)\le\sum_i G_R(p_{l'_i n'_i})
                   +C\left(s+j+\sum_i(n'_i)^2/l'_i\right).
\]
Consequently the weight factors can be replaced by \(W(Pv)^{-1}e^{C(s+j)}\) times a remaining Gaussian, for sufficiently small \(\beta\). The remaining Gaussian is treated below before summing the indices.

The factors in the derivative sum obey, with \(x^{\overline h}=x(x+1)\cdots(x+h-1)\),
\[
 (l_i+m_i/\beta^2)^{m_i}
        \le C^{m_i}\beta^{-2m_i}(1+\beta^2 l_i)^{\overline {m_i}}.
\]
This follows by comparing the \(j'\)-th factor to \((\beta^2 l_i+m_i)j'/m_i\). The multinomial sum of the rising factorial products is
\((j+\beta^2\sum l_i)^{\overline {s-r}}\), by expanding \((1-x)^{-\gamma}\). After the powers of \(\beta^{-2}\) this costs at most \((C L)^{s-r}\) under the size condition in the statement.

For the Fourier convolution estimate one may separate the Gaussian from this multinomial sum uniformly, even for \(m_i>l_i\). Indeed (3) with \(n'_i\) in the cone implies \(|n_i|\le C l_i+m_i\). For \(|n_i|\le 2 C l_i\) the inequality \(n_i^2/l_i\le C'((n_i')^2/l'_i+m_i)\) follows by splitting \(m_i\ge l_i\) and its complement. For larger \(|n_i|\) the factor \(e^{-c_5|n_i|}\) can be inserted at cost \(e^{C' m_i}\). Thus independent summable factors can always be retained of the form
\[
                 (1+l_i)^{-d_0-1}
          \exp(-c_6\min(n_i^2/l_i,|n_i|)).
\]
Their convolution at the shifted target is bounded by \(C^j(1+L)^{-d_0-1}\): one longitudinal index is at least \((L-s)/j\), use its pointwise bound and sum the others in \(\ell^1(\mathbb Z^2)\), absorbing the polynomial in \(j\). This bound does not depend on the particular allocation of the order, and the rising-factorial sum above applies pointwise before summing the indices.

Combining and dividing by \(L^s\), the remaining factor is at most
\[
       C^s\sum_{r=0}^s\binom{s}{r}(s/L)^r\beta^{s-r}
                  \le(C'\beta)^s .
\]
This proves (2). All estimates concerned the two true spectra on one supporting plane. No analytic behavior of the wall was used beyond the explicit support hypothesis.

# Proposition 267. Separated common roots at a supporting point force continuation along the entire positive ruling

## statement

Use the single original physical reference, supporting normal and coordinates of Proposition 265. Suppose at one tangent \(v_0\) there are two distinct finite \(b_1,b_2\) in \(\Re b>0\) such that on the support-side limits \(a=z=0\) the two true fields \(Y=(U^+,U^-)\) vanish at both. Assume
\[
          \det\big(\partial_b Y(b_1),\partial_b Y(b_2)\big)\ne0.
\]
At each zero assume there is a common regular zero graph on the adjacent open side reaching the point, with the same arriving fields. Then for some angular interval about \(v_0\) and constants \(c,C>0\),
\[
           |C_+(p)|+|C_-(p)|\le C e^{-c|p|}
\]
for all sufficiently large \(p\) in that interval. In particular both incoming and outgoing germs extend holomorphically at **every** point \(a=z=0,\ \Re b>0\) of every ruling in a smaller interval. The two \(b\)'s need not be close and may have different imaginary parts.

This is a restriction on actual singularities. At a support with this geometry, if one true phase fails to extend at one positive point of the ruling, all its simple carried common roots in the positive half-plane must have proportional two-component \(b\)-derivatives. The result does not assert that such a second root is present.

## proof

A constant basis change makes the first component simple at both roots. We use \(Y_1,Y_2\) for the changed fields and retain the original signs in estimates of \(C_\pm\). Take disjoint small fixed positively oriented circles \(\gamma_i\) about the two roots in the positive half-plane, enclosing no other first-component zeros at the base point. At nearby \(v\), on the real parameter patch \(a=it,\ z\) real near zero, we have
\[
     \frac1{2\pi i}\int_{\gamma_i}\frac{Y_2(t,z;b)}{Y_1(t,z;b)}\,db=0.   \tag{1}
\]
Here and below the first displayed argument denotes the boundary parameter \(t\). To check (1), for \(\Re a>0\) and real \(z\) the fields are ordinary holomorphic germs by the representation in Proposition 265. They are smooth up to the indicated patch, uniformly with \(b\)-derivatives by that representation. The simple first root persists on each disk, uniformly after shrinking the parameters. Its graph on the actual open side near the original point is connected after shrinking: the unique support point is the only circle contact, the tangency is nonfocal since \(\Re b>0\) and the wall has a strict supporting quadratic gap, and the differential of the clearance on the ruling is \(d\Re a\) as in Proposition 264. The graph is parametrized by \(a,z\) because \(\partial_b Y_1\ne0\). It follows by uniqueness on this open graph that the second component also vanishes there. For small changes of frame the interior roots lie on this same local graph, first by continuity on an open interior box and then by uniqueness throughout the connected parameter patch on \(\Re a>0,\ z\) real. Taking the limit proves (1). Equivalently one may assume (1) directly on such a patch. In particular this proof never selects the other bank of a cut.

Use the tails \(T\) of Proposition 265 in this same component basis, with its fixed narrow frequency cone. Let \(H=Y-T\) on the patch. For fixed large \(N\) the two entries of \(H\) are analytic there with uniform neighborhoods as \(v,\omega\) vary over a small closed arc and \([1,2]\). On the real patch \(H_1\) stays separated from zero on the circles by a constant independent of all sufficiently large \(N\). Both components are uniformly bounded there. Shrink complex neighborhoods depending on \(N\) to retain these bounds with a fixed factor. The ratio in (1) has the absolutely convergent expansion on the real patch
\[
 \frac{H_2}{H_1}
   +\frac{T_2}{H_1}-\frac{H_2T_1}{H_1^2}
   + \sum_{j\ge2}\left(
      \frac{H_2(-T_1)^j}{H_1^{j+1}}
       +\frac{T_2(-T_1)^{j-1}}{H_1^j}\right).                          \tag{2}
\]
A coefficient multiplying \(j\) tails is bounded by \(K^{j+1}\) on the smaller analytic neighborhood, for \(K\) independent of \(N\). Write its Taylor expansion in \(Z_1,Z_2\) from Proposition 266. The coefficients of degree \(s\) are bounded by \(K^{j+1}D_N^s\) upon increasing \(K\) by a fixed factor, with \(D_N\) finite for each fixed \(N\). The factors \(\omega\) in these coordinates are uniformly comparable to one.

We justify passage from this **local** identity to estimates of global Fourier coefficients. Choose a small inner box and a larger box strictly inside the real patch, in torus coordinates \((\omega t,z)\), on which the Taylor tails of any such coefficient beyond order \(S\) are bounded by \(K^{j+1}2^{-S}\). Use a cutoff equal to one on the inner box supported on the larger, bounded between zero and one and with derivatives in the first coordinate of order \(h\le M\) bounded by \((C_N M)^h\). For instance convolve the indicator of an intermediate box with \(M\) normalized short intervals of width proportional to \(1/M\) in each variable and a smaller smooth mollifier, staying within the margins. Differentiating one interval per derivative proves the estimate. The cutoff is understood as a function on the real torus.

Take \(M=\lfloor c_N L\rfloor\) with \(c_N>0\) small. The analytic term with \(j=0\), times the cutoff, has coefficient at \((L,0)\) bounded by \(C_N e^{-\tau_N L}\) by integrating by parts \(M\) times and using Cauchy bounds. For \(j\ge1\) truncate the expansion at \(j\le J,\ s\le S\), with \(J=S=\lfloor\kappa L\rfloor\) and \(\kappa>0\) small. Since the tails have arbitrarily small real sup norm for large \(N\), the errors on the larger box are \(O(2^{-S}+2^{-J})\), after taking \(N\) sufficiently large independently of \(\kappa\). Now replace the cutoff by one on the truncated terms. The difference is supported away from the origin. There the periodic tails are analytic with fixed uniform bounds depending on \(N\), by Proposition 265. Thus the coefficient error for each term of orders \(j,s\), including its Taylor coefficient, is bounded by
\[
         C_N^{1+j+s}(C_N M/L)^M.
\]
Indeed on a fixed smaller complex neighborhood away from the origin all its analytic factors together have sup norm at most \(C_N^{1+j+s}\); take derivatives by Cauchy and use the cutoff bounds. The order-zero estimate for the complement of the cutoff needs no differentiation at its inner zero region. Choose \(c_N\) sufficiently small and then \(\kappa\) sufficiently small. The sum of these errors is exponentially small in \(L\), uniformly in \(v,\omega,b\). This proves the replacement, with some positive rate depending on the choices. No global division by \(Y_1\) was used.

Suppose the bound of Proposition 266 holds with \(F\) nonnegative, supported within the chosen arc and positive near \(v_0\). In this proof the supposition means the bootstrap hypothesis (1) of that proposition for the physical spectra, for a fixed saturation \(R\). Choose \(\beta\) small with \(\beta N\le1\) and \(C\beta D_N\) as small as necessary, and make \(\kappa\) smaller to ensure \(J+S\le c\beta^2L\). Formula (2), Proposition 266 and summation of the geometric series show that the total contribution of \(j\ge2\) or \(j=1,s\ge1\) after contour integration is bounded by
\[
      C_0 (A^2+A\beta D_N)(1+L)^{-d_0-1} W(Pv)^{-1}.                 \tag{3}
\]
Here \(C_0\) is independent of \(N,\beta,R,A\), and \(A\) is chosen sufficiently small in advance. The \(s+1\) monomials at degree \(s\) and the fixed basis change are absorbed by increasing the geometric constants.

It remains to examine the actual linear term \(j=1,s=0\). Up to the scalar \(-\omega/(8\pi^2 P)\), its two circle integrals are the matrix with rows
\[
  \frac{1}{2\pi i}\int_{\gamma_i} e^{b k^2/(4P)}
        \left(-\frac{H_2(0,0;b)}{H_1(0,0;b)^2},
                      \frac{1}{H_1(0,0;b)}\right)\,db
\]
acting on the basis-changed vector of the two spectra at \(p=(P+k^2/(4P))v\). These matrices have a uniform inverse for all sufficiently large \(N,P\). As \(N,P\to\infty\) they tend uniformly to the corresponding rows for \(Y\) without the exponential. At \(v_0\) these rows are
\[
    \frac{1}{Y_1'(b_i)}
           \left(-Y_2'(b_i)/Y_1'(b_i),1\right)
\]
by the residue formula, and are independent. Shrink the arc at the start to keep this true. In particular the two equations test the **same** full physical frequency, without division by a small transverse damping factor.

We detail the bootstrap to avoid assuming decay at the outset. Fix \(d_0\) and \(F\). Choose \(A\) small enough that after the inverse estimate and conversion to the weight of (1) of Proposition 266 the quadratic part of (3) costs at most \(A/8\). Then choose \(N\) sufficiently large for all the preceding requirements, including the complex interpolation in Proposition 266, and with real unweighted supremum of \((1+|p|)^{d_0}|C_\pm(p)|\) below \(A/8\) on \(|p|\ge N/8\). Choose \(\beta\) so the other part costs at most \(A/8\), then the truncation and localization constants. All are independent of \(R\). Every sufficiently large frequency in the arc is attained by taking the large positive solution \(P\) of \(P+k^2/(4P)=|p|\), then an integer \(L\) and \(1\le\omega\le2\) with \(P=\omega L\). The two weights differ by only a uniform factor since \(|p-Pv|=O(P^{-1})\). Decrease the upper bound \(\varepsilon_0>0\) for \(\varepsilon\le\beta^2\) so the exponential truncation and localization errors remain exponentially small after weighting, since \(G_R(Pv)\le C P\). For all sufficiently large \(|p|\) these errors then cost less than \(A/8\) in the weighted supremum. On the remaining bounded frequency range decrease \(\varepsilon_0\) again to keep that supremum below \(A/2\) using the unweighted bound. Off the arc the weight is one.

Thus for each fixed \(R\) the assumed upper bound \(A\) on the weighted supremum improves to at most \(A/2\). At \(\varepsilon=0\) it holds strictly and the supremum is continuous in \(\varepsilon\) since \(G_R\le R\). It holds therefore up to \(\varepsilon_0\), uniformly in \(R\). Let \(R\to\infty\). This gives exponential decay on a smaller arc, with the claimed constants.

Finally near any positive \(b\) the integral in Proposition 265 converges holomorphically through \(a=z=0\) for directions in a still smaller arc. Indeed for \(|\xi|\le c'\lambda\) with \(c'>0\) small the spectral direction stays in the decay interval. Otherwise the factor \(e^{-\Re b\,\mu}\) gives exponential decay in \(\lambda+|\xi|\) locally uniformly. The remainder there is analytic already. The representation agrees with the true fields on the open side, proving the extension.

The hypothesis on the number and independence of roots is substantive. The real wall at the anchor is at \(b=0\) and in general supplies neither a fixed circle in \(\Re b>0\) nor a second residue identity of the form (1). A positive area of simple roots at different anchors does not give two at a single anchored direction.

# Proposition 268. Almost everywhere, a repeated regular contact has independent projective data

## statement

Let \(y\) range on an open patch of an actual source wall and \(v\) on its tangent unit circles. Take \(w=\nu(y)+iv\) and the complex lines \(y+\mathbb C w\). Suppose two distinct nonreal points \(P_i=y+\lambda_i w\), \(i=1,2\), are ordinary single nonfocal contacts with simple common root graphs as in Proposition 267, on true lifts from the end. Allow general anchor points here, without the strict supporting hypothesis for the independence assertion. Assume at least the first common graph is noncharacteristic on an interior open set in the connected local graph. For almost every such \((y,v)\) in the three-dimensional smooth parameter measure, the two vectors of ruling derivatives are independent.

Consequently among uniquely supporting points of positive curvature, up to a surface-times-angle null set, a single positive ruling supporting **two** such regular carried common roots in \(\Re b>0\) is removable for both actual phases on its whole positive part. On each open patch carrying two such roots, removal holds on an open dense full-measure subset of parameters. This is a multiplicity restriction at the level of the real unit tangent bundle.

## proof

Work on small charts with a constant field basis \(Y_1,Y_2\) for which the first component is simple in both ruling directions. The root maps and the ratios
\[
        \psi_i(y,v)=\rho_i(P_i),\qquad
         \rho_i=\partial_e Y_2/\partial_e Y_1
\]
are smooth there, using a constant derivative direction \(e\) nonvanishing for the first component at both zeros. In fact the root equation at a moving ordinary tangency is smooth in the real parameters and holomorphic in the complex ruling parameter by the integration by parts in Proposition 264, in local charts with uniform clearance off the marked anchor. Simplicity and the implicit function theorem apply. At the contact the zero graph is smooth up to the face with complex tangent \(T_i=\ker dY_1(P_i)\), because the field is simple and the face normal \(d\Re(w\cdot Z)\) is nonzero on the graph. The latter follows from \(w\notin T_i,\ w^2=0\). These statements persist on a smaller chart, with the same common graph on the adjacent open side by connectedness. In particular the derivative ratios restrict to that graph and have complex-linear differentials at the contact. The component basis and the direction can be chosen locally, and countably many charts suffice.

For precision on ranks, along a real variation,
\[
       w\cdot dP_i=i v\cdot dy .
\]
With \(u\) perpendicular to \(v\) in the real tangent plane, the remaining transverse component \(u\cdot dP_i\) on \(dy=t u\) is
\[
       (1+\lambda_i h)t+i\lambda_i\theta ,
       \qquad h=u\cdot d\nu[u],\quad \theta=u\cdot dv
\]
where \(\theta\) can vary freely for fixed \(t\). These two real parameters map isomorphically to one complex coordinate. Indeed nonfocal positive clearance gives \(\Re(1/\lambda_i)+h>0\), by differentiating the circle equation twice in unit tangent direction \(u\) at the anchor: its real normal acceleration is \(\Re(1/\lambda_i)\), to which the signed distance Hessian adds \(h\). Thus each contact map has rank three and parametrizes an open patch of the boundary of its graph.

At a density point of the locus \(\psi_1=\psi_2\), their differentials agree. The possible variations of the ordered pair of endpoints, complexified, fill exactly
\[
 \{(V_1,V_2)\in T_1\times T_2:\ w\cdot V_1=w\cdot V_2\}.               \tag{1}
\]
To see this, the real parameter variations have common coordinate \(i v\cdot dy\). With that coordinate zero the pair of remaining \(u\)-coordinates has matrix with rows \((1+\lambda_i h,i\lambda_i)\), of determinant \(i(\lambda_2-\lambda_1)\ne0\). On each \(T_i\) the coordinates \(w\cdot V_i,u\cdot V_i\) are independent since their ambient common kernel is \(\mathbb C w\). This proves (1). Consequently \(d\rho_1\) kills \(T_1\cap w^\perp\), taking \(V_2=0\). In the original tangent bundle this says \(X\psi_1=Y\psi_1=0\), where \(X\) rotates \(v\) towards \(u\) in its fiber and \(Y\) is a smooth lift of \(u\) at fixed frame angle. At almost every point of the equality locus these two smooth functions have zero differential as well, by taking density points once more. Hence \([X,Y]\psi_1=0\) there. The bracket projects onto \(-v\), so the three fields span the real tangent bundle of the chart. It follows that \(d\rho_1\) kills a real three-plane in \(T_1\), and thus all of \(T_1\).

We include the boundary uniqueness argument needed here. A holomorphic function smooth up to a smooth boundary patch and zero on a subset of positive surface measure there is identically zero on the adjacent connected domain. Indeed cut out a smoothly bounded subdomain meeting the patch in a smaller open piece retaining positive measure, for instance by flattening the boundary smoothly and using a smaller ball with a flattened face and rounded edges. Rescale the function \(f\) to have modulus below \(1/2\). Let \(d>0\) inside be a smooth defining function vanishing simply at the boundary and set \(\phi=e^{K d}-1\), so \(\Delta\phi\ge0\) in a collar for fixed large \(K\). The smooth nonnegative superharmonic functions \(v_\epsilon=-\log(|f|^2+\epsilon)\), \(0<\epsilon<1/4\), satisfy
\[
 \int_{\partial}v_\epsilon |\partial_\nu\phi|
       =\int(\phi\Delta v_\epsilon-v_\epsilon\Delta\phi)
       \le C\int_{\text{interior compact set}}v_\epsilon .
\]
If \(f\) is nontrivial the last integral is uniformly bounded by a finite cover by interior balls centered at nonzero values and the superharmonic mean inequality. The left side diverges on any positive-measure boundary zero set, proving the assertion.

If the equality locus had positive measure, both coordinate derivatives of the holomorphic ratio on the first graph would therefore vanish identically, using graph coordinates and the rank-three boundary chart. Its constant value \(c\) would make \(Y_2-cY_1\) vanish with its first derivatives on an interior noncharacteristic patch. There all remaining Taylor coefficients vanish recursively by the Helmholtz equation solved for the second normal derivative. Continuation back to the real end contradicts independence of the two phases: a nontrivial constant combination of \(e^{ikd\cdot x},e^{-ikd\cdot x}\) cannot tend to zero there, while both scattered corrections decay. This proves the asserted null set. Independence is open. Applying Proposition 267 at each eligible support proves the rest.

This argument uses the contact bracket in the native single-contact records of branch 37-current. The additional degree of freedom in (1) comes from two distinct points on the **same** ruling. Contacts on different tangent lines, or the real anchor where no nonzero \(\lambda_i\) chart is available, cannot be substituted.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
