# Exact allocation of the central half-plane atom

Keep the local right-angle geometry and the Taylor costs of **sp11-budget**. Throughout this chapter the physical full real jet (BG2) is zero, and the complete complex far fields differ. The incidence is invariant under \(M\), with coefficient one, and the unbounded common exterior contains the small positive axial cone. We derive the boundary and zero contributions that accompany the atomic inequality proved below in (AC10). The center-value estimate is strict at each fixed finite center. The atom alone can be saturated on an actual material, as proved in **sp12-critical-v2**.

## 1. A bounded normalization with rapid decay up to the two boundary rays

Let \(V=\Re(\eta U_A)\) with the fixed projection, \(e(\theta)=\cos\theta\,e_t+\sin\theta\,e_s\), and write
\[
          f(\theta,\tau)=\partial_x V(P+\tau e(\theta)),\qquad
          \psi(\theta)=\arcsin(\cos\theta/\sqrt2),\qquad
          \alpha(\theta)=\pi/(2\psi(\theta)).
\]
Complex evaluation always means analytic continuation of this real projection. Take \(D_1\) sufficiently large for the local crossing chart. Some finite transverse derivative
\(\partial_s^p\partial_x V(P+\tau e_t)\) is nonzero as a function of small positive \(\tau\), by the Cauchy and outgoing argument of **sp11-budget** §2. Fix the least such \(p\). Near that segment the Taylor expansion in the \(s\) coordinate shows that the angular coefficients below order \(p\) are identically zero, and
\[
      h(z)=\left.\frac{1}{p!}\partial_\theta^p f(\theta,\tau)
                         \right|_{\theta=0,\ \tau=(D_1+\sqrt z)^{-1}}
           =\frac{\tau^p}{p!}\partial_s^p\partial_x V(P+\tau e_t).
                                                                    \tag{AC1}
\]
These equalities hold by continuation as well. In the presence of the strict real outer arc and visibility of the whole positive axial segment, \(p=0\) by real analyticity. We may choose \(D_1\) arbitrarily large so that \(h(0)\ne0\), since the underlying real analytic function on the positive segment is nonzero. Use such a choice. Write \(\lambda_m=\pi/[12(m+1)]\), \(\alpha_m=\alpha(\lambda_m)\) and
\[
    h_m(z)=\lambda_m^{-p} f\left(\lambda_m,
                                    (D_1+z^{1/\alpha_m})^{-1}\right)
                      \qquad (\Re z\ge0).
                                                                    \tag{AC2}
\]
All powers use the principal branch. Then, after dropping finitely many initial \(m\),
\[
 \begin{gathered}
     h_m\longrightarrow h
         \quad\text{locally uniformly on the closed right half-plane},\\
     |h_m(z)|+|h(z)|\le C_q(1+|z|)^{-q}
                      \qquad (\Re z\ge0,\quad q=0,1,2,\ldots).
                                                                    \tag{AC3}
 \end{gathered}
\]
The convergence is holomorphic on a neighborhood of each compact subset of the closed half-plane away from zero, in the sense that a common neighborhood can be used for all sufficiently large \(m\).

Here are details. For \(\tau=\tau_1+i\tau_2=(D_1+z^{1/\alpha_m})^{-1}\) one has
\[
      \tan\psi(\lambda_m)(\tau_1-D_1|\tau|^2)\ge|\tau_2| .
\]
For \(0\le\theta\le\lambda_m\), the real disk centered at \(P+\tau_1 e(\theta)\) with radius \(|\tau_2|\) perpendicular to \(e(\theta)\) has normal coordinate \(a\) at least
\[
        \sin\psi(\theta)\,\tau_1-\cos\psi(\theta)|\tau_2|
                                     \ge c D_1|\tau|^2 .
\]
The points have distance \(O(|\tau|)\) from \(P\). A sufficiently large \(D_1\) thus places the disk with a collar of size \(c'|\tau|^2\) in the actual fluid. This geometry also holds at the central direction with exponent two. The real wave-disk formula of **cost7-rate** §4 gives holomorphy in \(\tau\) locally at each such point. To justify the bounds and the angular division in (AC2), we describe its action on the data.

Write \(F=\partial_x V\), \(e^\perp(\theta)=-\sin\theta\,e_t+\cos\theta\,e_s\), and \(Y_0=P+\tau_1 e(\theta)\). For a fixed wave number \(k\) the evaluation is
\[
  \partial_{\tau_2}\!\left[\tau_2
    \operatorname{avg}_{\omega\in S^2} e^{k\tau_2\omega_3}
           F(Y_0+\tau_2(\omega_1 e_x+\omega_2 e^\perp(\theta)))\right]
  + i\tau_2\operatorname{avg}_{\omega\in S^2} e^{k\tau_2\omega_3}
        \partial_{e(\theta)}F(Y_0+\tau_2(\omega_1 e_x+\omega_2 e^\perp(\theta))).
                                                                    \tag{AC4}
\]
In the first term \(\tau_1\) is fixed. This is the three-dimensional wave formula with an extra spatial coordinate having exponential factor \(e^{kv}\), for the two transverse coordinates and the extra coordinate. The two initial data are \(F\) and \(i\partial_{e(\theta)}F\). The Helmholtz equation gives the Cauchy–Riemann identity by wave uniqueness, or equivalently by real analyticity on the disk and continuation from \(\tau_2=0\). Interior analyticity gives holomorphic dependence locally also on the angular parameter. Finite compact families of disks with positive clearance permit a common neighborhood by the same formula and interior analytic estimates. For a compact set of \(z\)'s away from zero and infinity the formula therefore continues locally through the finite boundary, uniformly for small real \(\theta\) and exponents near two.

Every Taylor polynomial of \(F\) at \(P\) is odd in \(x\). Indeed (BG2) kills its \(x^0\) coefficients, and successive even derivatives in \(x\) follow by applying \(-(\partial_t^2+\partial_s^2+k^2)\) to the preceding ones. Replacing \(F\) by such a polynomial gives zero in (AC4) by symmetry of \(\omega_1\), including in the derivative term since \(e(\theta)\) has zero \(x\)-component. The identity holds throughout the angle range, so it also holds after any fixed number of angular derivatives with \(\tau\) fixed. For a prescribed power \(|\tau|^b\), subtract a Taylor polynomial of sufficiently high fixed order. The remaining real values and their finitely many differentiated data in (AC4) are \(O_b(|\tau|^b)\), using smoothness to the boundary and a smooth extension for Taylor remainder estimates. Angular derivatives of the moving points and unit vectors are bounded, and (AC4) has no inverse powers of the collar width. This proves the same rapid decay for each fixed angular derivative, uniformly for \(0\le\theta\le\lambda_m\).

Apply Taylor's formula in \(\theta\) at each fixed \(\tau\) of (AC2). Lower angular data vanish by continuation of their axial identities. The estimates through order \(p\) supply the uniform bound after division by \(\lambda_m^p\), with \(\alpha_m\le\alpha_0<3\). The next derivative gives local convergence to (AC1) as \(\tau\to(D_1+\sqrt z)^{-1}\) at each fixed \(z\), uniformly on compacta. Near \(z=0\) use interior analyticity at the real point \(\tau=1/D_1\) and the uniform continuity of the principal powers on the closed half-disk. This proves (AC3). In particular the \(h_m\) are nonzero functions for all sufficiently large \(m\) and uniformly bounded away from zero near \(z=0\).

## 2. A center identity and the exact amount available to the escaping zeros

For \(g=h\) or \(h_m\), choose \(M\ge\|g\|_\infty>0\) on the right half-plane. Write \(\mathcal Z_g\) for its interior zeros with multiplicities,
\[
  L_g(v)=-\log|g(iv)/M|,\qquad
  G(q,\zeta)=\log\left|\frac{q+\bar\zeta}{q-\zeta}\right|
                    \qquad(q>0).
\]
Let \(b(g)\) be its singular inner coefficient at infinity in the right half-plane, defined precisely below. Thus \(b(h)=b_p\) refers to the central angular coefficient of order \(p\), and \(b(h_m)\) refers to the **individual oblique function** (AC2). This distinction matters. For every \(q>0\) with \(g(q)\ne0\) we have the exact formula
\[
  -\log|g(q)/M|
     = q b(g)
       +\sum_{\zeta\in\mathcal Z_g}G(q,\zeta)
       +\frac1\pi\int_{\mathbb R}\frac{q L_g(v)}{q^2+v^2}\,dv .
                                                                    \tag{AC5}
\]
Here is a proof and the precise normalization. Map the half-plane to the disk by \(\xi=(z-q)/(z+q)\). In these coordinates the zeros \(\xi_j\) are nonzero and Jensen's formula at radius \(r<1\) gives
\(\sum_{|\xi_j|<r}\log(r/|\xi_j|)\le-\log|g(q)/M|\).
Equivalently, factor out the zeros inside that circle and apply the mean value identity for the remaining harmonic logarithm. Let \(r\uparrow1\), obtaining \(\sum_j(1-|\xi_j|)<\infty\), or \(\sum_{\zeta\in\mathcal Z_g}\Re\zeta/(1+|\zeta|^2)<\infty\) by the disk map. Divide \(g/M\) by any finite product of the factors \((\xi-\xi_j)/(1-\overline{\xi_j}\xi)\). The quotient is bounded by one by applying the maximum principle at circles tending to the boundary where the product modulus tends uniformly to one. Thus the finite sums of the Green terms are dominated by \(-\log|g/M|\). Their limit is locally normally convergent away from the zeros by Blaschke summability and the Green formula, since for large \(|\zeta|\) on compact sets the summand is \(O(\Re\zeta/|\zeta|^2)\), and the zeros here are locally finite up to the finite boundary. The latter follows from continuation and nonvanishing near zero. The singularity at each interior zero cancels after subtraction. The remainder is nonnegative harmonic on the whole disk.

For that remainder take the boundary densities equal to its values on circles of radii tending to one, against normalized angular measure. The total mass is the value at the center. A weakly convergent subsequence of these finite measures yields its Poisson representation by the ordinary circle formula and uniform kernel convergence at each interior point. The atom at \(\xi=1\) contributes \(b(g)\Re z\), with \(b(g)\) equal to that mass divided by \(q\), since \((1-|\xi|^2)/|1-\xi|^2=\Re z/q\). At other boundary points the disk Poisson kernel times normalized angular measure in the parameter \(iv\) equals \(\Re z\,dv/(\pi|z-iv|^2)\), directly by the disk map.

On each compact boundary interval where \(g\) has no zeros, the remainder is bounded near the interval by \(-\log|g/M|\). It has boundary values \(L_g\) there, since the Green sum tends to zero locally uniformly. Indeed the zeros avoid a neighborhood of such an interval, and the terms for large \(|\zeta|\) are bounded there by \(C\Re z\, \Re\zeta/|\zeta|^2\) for the interior argument \(z\) approaching the interval. Use Blaschke summability and the finitely many remaining terms. At zero the same proof applies by continuity and nonvanishing. Thus the representing measure on these intervals has precisely the indicated density, by taking the weak limit of the positive harmonic boundary values on smaller concentric disks in the disk model. The remaining finite boundary points are isolated zeros, at most countably many, admitting a local logarithmic bound on the radial growth of the positive harmonic remainder by (AC3) and local factorization. No such point can carry an atom, which would give inverse-distance growth. This proves (AC5), including integrability of \(L_g/(1+v^2)\). There is no unaccounted finite-boundary singular measure.

The coefficient is intrinsic. For \(S\to\infty\),
\[
   \int_1^2\left|-\frac{\log|g(Su)|}{S}-b(g)u\right|\,du
                                            \longrightarrow0 .   \tag{AC5a}
\]
Indeed the uniform bound
\[
       S^{-1}\int_1^2 G(Su,\zeta)\,du
                  \le C\frac{\Re\zeta}{S^2+|\zeta|^2}
\]
follows by scaling to \(\zeta/S=\sigma\). The kernel is \(\frac12\log(1+4u\Re\sigma/|u-\sigma|^2)\). Outside a fixed neighborhood of \([1,2]\) bound the logarithm by its increment. Near the interval use uniform integrability of translated real logarithmic singularities, since \(\Re\sigma/(1+|\sigma|^2)\) is bounded below there. The scaled boundary integral in (AC5) costs at most \(C\int L_g(v)/(S^2+v^2)\,dv\). Both bounds tend to zero after summation or integration by dominated convergence, proving (AC5a). This characterization is invariant under nonzero constant factors and multiplication or division by a fixed power of \(1+z\) when using a bounded normalization. Changing \(D_1\) in an angular coefficient also preserves its atom. At positive large \(Su\) the two arguments correspond by \(Su\mapsto(\sqrt{Su}+\Delta)^2\), with \(\Delta\) the fixed difference of shifts. After dividing by \(S\) this real change tends in \(C^1([1,2])\) to the identity. Apply (AC5a) also on \([1/2,1]\) and \([2,4]\) by fixed rescalings. The same statement for (AC2) at a fixed \(m\) uses \(Su\mapsto((Su)^{1/\alpha_m}+\Delta)^{\alpha_m}\). All assertions remain valid for a zero of finite order at \(z=0\) in the local power variable \(z^{1/\alpha_m}\) or \(\sqrt z\), in which case its growth in the logarithmic representation excludes a boundary atom there.

Fix \(q>0\) with \(h(q)\ne0\), so \(h_m(q)\ne0\) eventually. Use a common \(M\) for (AC5) given by (AC3). Then
\[
 \lim_{R\to\infty}\limsup_{m\to\infty}
 \left|\,b(h)-b(h_m)
       -2\!\!\sum_{\zeta\in\mathcal Z_{h_m},\ |\zeta|>R}
                                     \Re(1/\zeta)
       -\frac1\pi\int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv\,\right|=0.
                                                                    \tag{AC6}
\]
One may first take \(R\) avoiding the moduli of zeros of \(h\) on the closed half-plane. On each such compact half-disk the sum of the Green terms for \(h_m\) converges to the central sum there. In fact (AC3) and local factorization or Rouché's theorem give convergence of zeros about each interior zero, and zeros converging to boundary zeros contribute vanishing Green terms with bounded multiplicity. There are no additional zeros on the remaining compact set. Also \(L_{h_m}\to L_h\) in \(L^1([-R,R])\). Near a boundary zero factor off all the finitely many approaching complex zeros, including those just outside the half-plane, using the common continuation in (AC3). The remaining analytic factors converge and stay bounded away from zero on a smaller disk. For an approaching zero \(\zeta_m\), the positive logarithmic singularity in \(-\log|iv-\zeta_m|\) is bounded above by \(\log^+(1/|v-\Im\zeta_m|)\), whose integral on any interval of length \(\epsilon\) is \(O(\epsilon(1+|\log\epsilon|))\) uniformly. This proves the asserted convergence, including the integrals with the Poisson kernel.

For \(|\zeta|>R>2q\),
\[
       q^{-1}G(q,\zeta)
             =2\Re(1/\zeta)\big(1+O(q^2/R^2)\big).
\]
This follows from the real inverse hyperbolic tangent at \(2q\Re\zeta/(|\zeta|^2+q^2)\). Likewise \(1/(q^2+v^2)=v^{-2}(1+O(q^2/R^2))\) for \(|v|>R\). The left side of (AC5) stays bounded for \(g=h_m\). Thus after division by \(q\) both approximations introduce \(O_q(R^{-2})\) absolute error in the sum. Pass first in \(m\) on the compact parts of (AC5) and then in \(R\), using (AC5) for \(h\). This proves (AC6). Monotonicity of the tail sums in \(R\) fills the excluded radii by squeezing.

Let a collection of real zeros with multiplicity be chosen in the scheduled intervals \(\tau=(D+(2j+v)^{1/3})^{-1},\ 0\le v\le1\) of the true real reading \(f(\lambda_m,\tau)\), and let
\[
             W_m^\#=\sum_j k_{mj} j^{-\alpha_m/3}
\]
with one count per chosen zero, repetitions allowed only up to multiplicity. In particular two distinct vanishing endpoints count twice. For those zeros the transformed argument is
\[
     \zeta=(D-D_1+(2j+v)^{1/3})^{\alpha_m},\quad 0\le v\le1,
       \qquad j=2^m(2l-1),\quad l\ge1 .
\]
They all go to infinity uniformly as \(m\to\infty\), and
\[
     2/\zeta
       =2^{1-\alpha_m/3}\big(1+O(2^{-m/3})\big)j^{-\alpha_m/3}.
\]
By (AC5) their total reciprocal sum is uniformly bounded, so \(W_m^\#\) is bounded as well for all large \(m\). Denote the remaining multiset of interior zeros by \(\mathcal Z_m^{\rm rem}\). We obtain
\[
 \begin{split}
  b(h)={}& 2^{1/3} W_m^\# + b(h_m)
            +2\!\!\sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>R}
                                                \Re(1/\zeta)\\
         &\hspace{14mm}+\frac1\pi\int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv
                         +o_{R,m}(1),                            \tag{AC7}
 \end{split}
\]
where the absolute error tends to zero in the order of limits in (AC6). In particular
\[
       \limsup_{m\to\infty}\big(2^{1/3}W_m^\#+ b(h_m)\big)\le b(h).
                                                                    \tag{AC8}
\]
This refines the estimate by the first nonzero coefficient. For the bound by the infimum over **all** angular coefficients see (AC10) below. In (AC7) every remaining term after the selected mass is nonnegative up to the specified vanishing error. It follows that if \(2^{1/3}W_m^\#\to b(h)\), then
\[
 \begin{split}
      b(h_m)&\to0,\\
      \lim_{R\to\infty}\limsup_m
          \sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>R}
                                           \Re(1/\zeta)&=0,\\
      \lim_{R\to\infty}\limsup_m
              \int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv&=0 .
 \end{split}                                                       \tag{AC9}
\]
Conversely these three conditions imply that saturation. A subsequential saturation has the same consequences along the subsequence. The last condition and the compact \(L^1\) convergence prove convergence in \(L^1(dv/(1+v^2))\) of the logarithmic boundary costs. The second condition controls all extra interior zeros, real or complex, with the indicated Green weight. In particular no other disjoint escaping real list can have positive limiting reciprocal mass on a saturated subsequence.

## 3. The exact amount available beyond the logarithmic scale

The infimum over all angular coefficients has a corresponding exact accounting. Use
\[
  h^{[k]}(w)=
     \left.\frac1{k!}\partial_\theta^k
             f(\theta,(D_1+\sqrt w)^{-1})\right|_{\theta=0},
 \quad b_k=b(h^{[k]}),\quad b_*=\inf_k b_k,\quad S_m=\log(m+1),
\]
where an identically zero function has coefficient \(+\infty\). Thus \(h^{[p]}=h\), and \(0\le b_*\le b_p<\infty\). The superscript here is an angular Taylor index. We will show
\[
 \begin{split}
 b_*={}& 2^{1/3}W_m^\# + b(h_m)
       +2\!\!\sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>L S_m}
                                    \Re(1/\zeta)\\
       &+\frac1\pi\int_{|v|>L S_m}\frac{L_{h_m}(v)}{v^2}\,dv
                              +o_{L,m}(1),                         \tag{AC10}
 \end{split}
\]
where \(\lim_{L\to\infty}\limsup_{m\to\infty}|o_{L,m}(1)|=0\). This strengthens (AC8). It allows all the individual oblique atoms, and the additional escaping complex zeros and boundary costs, to be charged against the same infimum.

### 3.1. Logarithmic limit in the half-plane

For \(z\) in the open right half-plane put
\[
       \Theta_m(z)=-S_m^{-1}\log |h_m(S_m z)/M|,
 \qquad
       \Theta(z)=\min_{k\ge p}\{k-p+b_k\Re z\}.
\]
Ignore identically zero coefficients in taking the minimum. We claim
\[
                   \Theta_m\longrightarrow\Theta
                         \quad\text{in }L^1_{\rm loc}.             \tag{AC11}
\]

First, on each compact subregion \(K\) of the open right half-plane the \(\Theta_m\) have uniformly bounded \(L^2\) norms. For complex \(z\) use (AC5) with \(G(z,\zeta)=\log|(z+\bar\zeta)/(z-\zeta)|\), atomic part \(b(g)\Re z\) and kernel \(\Re z/|z-iv|^2\). This is the same harmonic representation. For any \(S\ge1\),
\[
 \begin{split}
  \|S^{-1}G(Sz,\zeta)\|_{L^2(K)}
      &\le C_K\frac{\Re\zeta}{S^2+|\zeta|^2},\\
  \left\|S^{-1}\frac{\Re(Sz)}{|Sz-iv|^2}\right\|_{L^2(K)}
      &\le \frac{C_K}{S^2+v^2}.
 \end{split}                                                       \tag{AC12}
\]
For the first bound scale to \(\sigma=\zeta/S\) and use \(G(z,\sigma)=\frac12\log(1+4\Re z\Re\sigma/|z-\sigma|^2)\). Away from a fixed neighborhood of \(K\) the direct upper bound by the fraction suffices. Near \(K\), \(\Re\sigma/(1+|\sigma|^2)\) is bounded below and the logarithmic singularities have uniformly bounded \(L^2\) integrals by translation. The second bound is immediate from the positive distance of \(K\) from the boundary. At the fixed center \(q\) in §2, (AC5) bounds all the atoms and the total masses
\[
       \sum_{\zeta\in\mathcal Z_{h_m}}\frac{\Re\zeta}{1+|\zeta|^2}
                   +\int_{\mathbb R}\frac{L_{h_m}(v)}{1+v^2}\,dv
                          \le C .
\]
For the zero sum use \(G(q,\zeta)\ge 2q\Re\zeta/(q^2+|\zeta|^2)\). Applying (AC12) proves the uniform \(L^2\) bound.

For each **fixed** nonzero \(h^{[k]}\), the same estimates and dominated convergence give
\[
        -S^{-1}\log|h^{[k]}(Sz)|\ \longrightarrow\
                              b_k\Re z \quad\text{in }L^2(K).    \tag{AC13}
\]
These fixed angular derivatives are bounded by (AC4) at \(\theta=0\), and have analytic continuation across every finite nonzero boundary point. At zero each is analytic in \(\sqrt z\) and a possible zero there has only finite order in that variable. Its logarithmic growth in the representation cannot support a boundary atom. Thus the proof of (AC5) and (AC12) applies. The constants for (AC13) may depend on \(k\).

To link (AC13) to (AC2), put \(w=(S_m z)^{2/\alpha_m}\). The map \(z\mapsto w/S_m\) tends to the identity with its first derivatives on \(K\), since \(\alpha_m-2=O((m+1)^{-2})\). It is univalent with Jacobian bounded below there for large \(m\) and has image in a fixed compact subregion of the right half-plane. Thus (AC13) holds for these substituted arguments in \(L^2(K)\). Taylor expansion in the real angle at fixed \(\tau=(D_1+\sqrt w)^{-1}\), using (AC4) to bound every fixed angular derivative uniformly as in (AC3), gives for each fixed integer \(P>p\)
\[
        h_m(S_m z)
          =\sum_{p\le k<P}\lambda_m^{k-p}h^{[k]}(w)
                         +O_{P,K}(\lambda_m^{P-p}).
\]
The negative logarithm of the modulus of each nonzero summand divided by \(S_m\) tends in measure to \(k-p+b_k\Re z\), since \(-\log\lambda_m=S_m+O(1)\). Take \(P-p>1+\sup_K b_p\Re z\). For all points other than finitely many vertical lines of equality between distinct affine expressions, the limiting minimum is unique. On any subsequence pass to a further subsequence with pointwise almost everywhere convergence for all these finitely many terms. At every point of unique minimum with this convergence the largest term in modulus dominates the others and the remainder exponentially. Thus \(\Theta_m\to\Theta\) in measure. The uniform \(L^2\) bounds prove (AC11).

### 3.2. Identifying the mass at infinity

On the one-point compactification of the closed right half-plane form the bounded positive measures \(\mu_m\) as follows. Give infinity mass \(b(h_m)\), each zero \(|\zeta|>1\) at its scaled location \(\zeta/S_m\) mass \(2\Re(1/\zeta)\), and push the measure \(L_{h_m}(v)\,dv/(\pi v^2)\) on \(|v|>1\) to \(iv/S_m\). Boundedness is from (AC5). For the interior variable \(z\) set
\[
  \mathcal K(z,\sigma)=
    \begin{cases}
      G(z,\sigma)/(2\Re(1/\sigma)),&\Re\sigma>0,\\
      |\sigma|^2\Re z/|z-\sigma|^2,&\Re\sigma=0,\ \sigma\ne0,\\
      0,&\sigma=0,\\
      \Re z,&\sigma=\infty .
    \end{cases}                                                    \tag{AC14}
\]
As a function of \(\sigma\) integrated against any compactly supported smooth test in \(z\), this is continuous on the compactification. For interior \(\sigma\) use the integrable logarithmic singularity, for finite nonzero imaginary \(\sigma\) the explicit logarithm in (AC12), and for the two ends its expansion or (AC12). The \(L^2(K)\) norm of the kernel is uniformly bounded in \(\sigma\). By (AC5) the functions \(\Theta_m\) agree with \(\int\mathcal K(z,\sigma)d\mu_m(\sigma)\) up to a term tending to zero locally in \(L^2\), since the contributions of unscaled \(|\zeta|\le1,\ |v|\le1\) are \(O_K(S_m^{-2})\) by (AC12).

For any subsequential weak limit \(\mu\), (AC11) gives
\[
                   \Theta(z)=\int\mathcal K(z,\sigma)d\mu(\sigma)
                                \qquad\text{in distributions}.
\]
To find the mass at infinity, average \(\Theta(qz)/q\) against a nonnegative smooth test in a fixed compact interior region, normalized by the integral of \(\Re z\) being one. Use \(\mathcal K(qz,\sigma)/q=\mathcal K(z,\sigma/q)\) for \(q>0\). As \(q\to\infty\) the kernel averages tend to zero for every finite \(\sigma\), and are one for infinity. They are uniformly bounded by (AC12). On the other hand \(\Theta(qz)/q\to b_*\Re z\), bounded above by \(b_p\Re z\), by its defining minimum. Hence every such weak limit has
\[
                  \mu(\{\infty\})=b_* .                           \tag{AC15}
\]
For completeness this implies
\(\lim_{L\to\infty}\limsup_m|\mu_m(\{|\sigma|>L\})-b_*|=0\), with infinity included. For the lower bound take a subsequence minimizing the tail at fixed \(L\) and pass to a weak limit, using the open set \(|\sigma|>L\). For an upper-bound violation take \(L_i\to\infty\) and \(m_i\to\infty\) with tail mass at least \(b_*+\epsilon\). A weak limit then has at least this mass on every fixed closed tail, hence at infinity, a contradiction. Every selected scheduled zero lies on the large tail for each fixed \(L\) and sufficiently large \(m\), since \(j\ge2^m\). Its contribution is exactly the one computed in §2. This proves (AC10).

### 3.3. The zeros forced at the intermediate scale

The concave function \(\Theta\) of \(\Re z\) is piecewise affine, with only finitely many breakpoints on each bounded interval, since the intercepts are distinct nonnegative integers. At every positive breakpoint \(q_l\) let \(\Delta_l>0\) be the drop of its slope. The initial slope is \(b_p\) and the limiting slope is \(b_*\) since \(\Theta(t)/t\to b_*\). In particular \(\sum_l\Delta_l=b_p-b_*\). From (AC11), using \(\Delta\log|z-\zeta|=2\pi\delta_\zeta\), the zero measures satisfy
\[
       \frac1{S_m}\sum_{\zeta\in\mathcal Z_{h_m}}\delta_{\zeta/S_m}
          \ \longrightarrow\
                \frac1{2\pi}\sum_l\Delta_l\,\delta_{\Re z=q_l}\,
                                                    d(\Im z)       \tag{AC16}
\]
on compact subsets of the open right half-plane. Indeed these are \(-\Delta\Theta_m/(2\pi)\) and their distributional limit. Positivity gives local boundedness of the masses by testing with smooth cutoffs, hence convergence also against continuous compactly supported tests. The contribution to the limiting weighted zero mass \(2\Re(1/\zeta)\) from the full line at \(q_l\) is
\[
            \frac{\Delta_l}{2\pi}
                \int_\mathbb R\frac{2q_l}{q_l^2+v^2}\,dv
                    =\Delta_l.
\]
This computation can be used for lower bounds by taking compactly supported tests and then increasing their supports. It still gives the same bound if the real axis is excluded, since the limiting line measures have no atom there. Thus for every fixed \(R>0\),
\[
  \liminf_{m\to\infty}2\!\!\!
       \sum_{\substack{\zeta\in\mathcal Z_{h_m},\ |\zeta|>R\\
                                      \Im\zeta\ne0}}
                                   \Re(1/\zeta)\ge b_p-b_* .       \tag{AC17}
\]
In particular any drop in the minimum costs actual nonreal complex zeros. The proof uses only true continuation inside the half-plane, with no extension of a physical field through its obstacle.

If \(2^{1/3}W_m^\#\to b_*\), use (AC17) to subtract this compulsory cost from (AC7). This gives
\[
   b(h_m)\to0,\qquad
   \lim_{R\to\infty}\limsup_m
       \left(\sum_{\substack{\zeta\in\mathcal Z_m^{\rm rem}\\
                                           \zeta>R\ \mathrm{real}}}
                               \frac1\zeta
              + \int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv\right)=0 .  \tag{AC18}
\]
All terms are nonnegative, and the escaping nonreal mass is exactly \(b_p-b_*\) in the corresponding iterated limits. There can be no additional positive real escaping mass, even on unscheduled intervals. Equation (AC10) gives the more precise statement for all zeros beyond \(L\log(m+1)\). For \(b_p=b_*\) these conclusions reduce to (AC9). They hold along any saturating subsequence as well. In particular, a uniform positive lower bound on the individual oblique singular coefficients, or an extra positive escaped real mass, yields a strict improvement over the selected-weight bound alone.

## 4. Adding the one-point Taylor cost at a fixed center

Take now \(M=\|h\|_\infty\) for (AC5) applied to \(h\). The uniform normalization for the \(h_m\) may be larger. The change of \(M\) is immaterial to all escaping costs, since it adds a constant to a logarithm integrated against \(v^{-2}\) at infinity. For \(C_N=C_N(A)\) as in (BG1), take the good indices
\[
        \mathcal I=\{j\ge j_*:2^j\ge
                              2\lceil B_0 C_{2^j}^{\,8}\rceil\}.
\]
Here \(B_0\) is the cap constant in **cost7-rate** and \(j_*\) can be chosen sufficiently large for the fixed material and \(p\). Write \(V_N\) for the left endpoint of (BG8). The estimate there with transverse derivative \(p\) gives
\[
             L_h(v)\ge c\,2^j\qquad
                   (V_{2^j}\le v\le2V_{2^j},\ j\in\mathcal I).   \tag{AC19}
\]
To see this for the exact supremum normalization, remove the fixed polynomial normalization from (BG8) and insert \(\tau^p/p!\) by (AC1). This costs at most \(C+C\log(1+|v|)\), bounded by \(C'(1+j)\) since \(C_{2^j}\le C 2^{j/8}\) at good indices. It is absorbed by increasing \(j_*\). In a family with common local bounds and strict arc as in (BG6), \(p=0\), the uniform positive lower bound on a compact center segment supplies a uniform lower bound for \(M\), and \(j_*\) is common.

The two parities in (BG8) cover each positive \(v\) at most twice. Thus for \(q\in[1,2]\) with \(h(q)\ne0\), (AC5), (AC10) and (AC19) give the additive bound
\[
 \begin{split}
     &q\,\limsup_m\big[2^{1/3}W_m^\#+b(h_m)\big]
       + q(b_p-b_*)+
          \sum_{\zeta\in\mathcal Z_h}G(q,\zeta)
       +c\,q\sum_{j\in\mathcal I}\frac1{j C_{2^j}^2}\\
     &\hspace{30mm}<-\log\frac{|h(q)|}{\|h\|_\infty}.              \tag{AC20}
 \end{split}
\]
One can replace the limsup by the full quantity \(b_*\) in (AC10) with all remaining tail costs. The constant in (AC20) comes from integrating (AC19) on the positive half of the boundary. On the negative half there is strictly positive unspent boundary integral, because (AC3) makes \(L_h(v)\to+\infty\) as \(v\to-\infty\). This proves strictness independently of the choice of a polynomial denominator. On a family as in (BG6) with uniform fixed-order bounds at the point the strict gap is uniform on \([1,2]\): one finite order in the proof of (AC3) and the common lower bound for \(M\) give \(L_h\ge1\) on a fixed negative interval of positive length. For other fixed \(q>0\), the same argument works with \(q\)-dependent constants or simply with the exact boundary integral (AC5).

In particular a genuine nonzero physical reading cannot spend its whole finite-center value on the atom. The exact scalar optimum over all centers is nevertheless
\[
             \inf_{\substack{q>0\\ h(q)\ne0}}
                     \frac{-\log(|h(q)|/\|h\|_\infty)}{q}
                           = b_p .                               \tag{AC21}
\]
Every finite center gives a strict upper bound for \(b_p\) by (AC5) and the positive boundary term. The reverse approximation follows from (AC5a) on real intervals tending to infinity, choosing a nonzero point with error tending to zero in the normalized logarithm. Formula (AC21) is an infimum for a fixed reading of one material. It must be distinguished from saturation of the atomic bound in (AC10) by actual zeros on different oblique directions. The latter equality is realized in **sp12-critical-v2**.
