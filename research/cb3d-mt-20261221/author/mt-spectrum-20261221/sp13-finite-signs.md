# Finite sign tests giving a quantitative far-field bound without any prescribed jet

Use the model coordinates and full three-dimensional physical experiment of **sp12-farfield**. Thus \(M\) is reflection across \(x=0\), the incident field is the coefficient-one plane wave \(e^{iz}\), and \(P\) is an exposed smooth right-angle crossing of \(A,MA\). Put
\[
   V=\Re(\eta U_A),\qquad \mathcal W=\eta(U_A-U_A\circ M),
       \qquad \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)},
       \qquad |\eta|=1 .
\]
The far-field normalization is \(e^{iR}/(4\pi R)\), and \(\eta\) is a single fixed phase throughout the observations of a material. **No Taylor rows, bound on high-order graph remainders, known nonzero arc, or lower bound for \(\mathcal E\) is required.** We use a local quadratic graph bound, fixed-order local field bounds, and access from a fixed interior ball to the outer sphere in the unbounded common exterior. All details of the needed priors are given below.

The mechanism is to take divided differences in descending index order on nested half-disks. The radial zeros give an exponential bound there. A harmonic measure estimate on the curved boundary recovers the cost of division even if the largest index grows arbitrarily rapidly compared with the others.

## 1. Priors and the finite quantitative statement

Keep the data \(r_0,B_H,B\) of §1 of **sp12-farfield**. In the graph box the own fluid is \(a>H(u,s)\), with \(|H(Y)|\le B_H|Y|^2\), and
\(|\partial_x V|,|\nabla\partial_x V|\le B\), \(B\ge1\). Set
\[
 D_0\ge\max(100,16/r_0,100(1+B_H)),\qquad
 D_1=D_0+1,\qquad t_*=(D_1+1)^{-1},\qquad M_0=10B.
\]
Choose \(r\le t_*^2/4096\), \(R\), \(J\), \(M_{\rm path}\ge40B\) as in that chapter. Explicitly, assume each point on the sphere of radius \(R\) enclosing the materials can be reached from \(Y_0=P+t_*e_t\) by at most \(J\) steps of size at most \(r/2\), ending within \(r/2\) of the sphere point. The balls of radius \(4r\) at the chain centers must be in the unbounded common exterior, with \(|\mathcal W|\le M_{\rm path}\). Write
\[
        C_r=16e^{5r/2},\qquad
        \mathcal C=\frac{1024\pi^3 R^2 e^{r/2}}{r}
                                      C_r^2 M_{\rm path}^2 .
\]

Use the prescribed schedule
\[
 \begin{split}
  \lambda_m&=\frac{\pi}{12(m+1)},\qquad
  e(\theta)=\cos\theta\,e_t+\sin\theta\,e_s,\qquad
  \alpha_m=\frac{\pi}{2\arcsin(\cos\lambda_m/\sqrt2)},\\
  j&=2^m(2l-1),\quad l\ge1,\qquad
   X_j^v=P+(D+(2j+v)^{1/3})^{-1} e(\lambda_m),\qquad v=0,1 ,
 \end{split}
\]
with \(D>0\) the actual schedule shift, unchanged by \(D_0,D_1\). Fix \(m_0\) sufficiently large that, for every \(m\ge m_0\),
\[
     m+1\ge 64(D_1+1),\qquad
     2^{m/3}\ge 2(D+D_0+1),\qquad
     2^{2m/3}/8\ge 4(1+(m+1)/16)^2.                              \tag{FS1}
\]
These elementary inequalities can be tested at \(m_0\) beyond the point where exponential growth dominates the polynomial ratios. All intervals of such directions are in the actual chart, as is seen in §2.

In each direction \(m\ge m_0\), take any finite selection \(\mathcal J_m\) of distinct indices in its progression. A true weak sign test on an index means
\[
                 \partial_x V(X_j^0)\,\partial_x V(X_j^1)\le0.
                                                                    \tag{FS2}
\]
For exact tests define the finite mass
\[
                   S_m=\sum_{j\in\mathcal J_m} j^{-\alpha_m/3}
                                                                    \tag{FS3}
\]
on the indices where (FS2) holds. For tests with errors, §2 gives a computable replacement \(S_m^{\rm eff}\). Use \(S_m^{\rm eff}=S_m\) for exact data.

Choose any \(K\ge1\) distinct selected directions \(m_1>m_2>\cdots>m_K\ge m_0\) whose effective masses are all at least \(s>0\). Write \(m_{\min}=m_K\) and
\[
 \begin{split}
     \sigma&=\left(\frac{s}{8}-
         \frac{2048 K^2}{\pi(m_{\min}+1)^2}
                           \log(16(m_{\min}+1)^2)\right)_+,\\
     d_*&=\min\big(1,\ e^{-3\sigma/4}+(3/8)^K\big).
 \end{split}
\]
Then the true far fields satisfy
\[
                           \mathcal E^2\le\mathcal C\,d_*^{\,2^{-J}} .
                                                                    \tag{FS4}
\]
There is no dependence on \(m_1\), on the gaps between the chosen directions, or on the number of sample points in the lists except through the given masses.

Here is a useful consequence with no optimization of the list. If \(H\) is an integer at least \(10^6\) and **at least \(H\) distinct directions \(m\ge m_0\) each have effective mass at least \(H\)**, then
\[
                 \mathcal E^2\le
                     2\mathcal C\exp[-(3/64)2^{-J}H] .           \tag{FS5}
\]
Take \(K=\lfloor H/2\rfloor\) of the largest indices among a choice of \(H\) such directions. Then \(m_{\min}+1\ge H/2\), and \(\log(16x^2)/x^2\) decreases for \(x\ge1\). The subtracted term is at most \((2048/\pi)\log(16(H+1)^2)\le H/16\) for \(H\ge10^6\). Hence \(\sigma\ge H/16\), yielding (FS5). The large integer is just a convenient explicit cutoff. For smaller tests (FS4) is preferable.

Thus a sufficient finite condition for \(\mathcal E\le\varepsilon\) is the count condition in (FS5) with
\[
     H\ \ge\ \max\left(10^6,\
             \frac{64}{3}\,2^J\log\frac{2\mathcal C}{\varepsilon^2}\right).
                                                                    \tag{FS6}
\]
Conversely if \(\mathcal E\ge\varepsilon_0>0\), such a count forces \(H\le(64/3)2^J\log(2\mathcal C/\varepsilon_0^2)\). This is a geometry and field cost on the actual finite experiment. A fixed discrepancy and unbounded counts cannot coexist with all the displayed priors uniform. A nonzero reflected-wall reading with uniform additional clearances and bounds as in (AF6) gives one way of certifying \(\varepsilon_0\). It is not assumed for the estimate.

## 2. Uniform radial control on the nested half-disks

Let
\[
       f(\theta,\tau)=\partial_x V(P+\tau e(\theta)),\qquad
       F(\theta,w)=f(\theta,(D_1+\sqrt w)^{-1}).
\]
For complex variables use the holomorphic continuation of this real projection. Two bounds are needed:
\[
 \begin{split}
       |g_m(z)|&\le M_0,\quad
       g_m(z)=f(\lambda_m,(D_0+z^{1/\alpha_m})^{-1})
                                                    &&(\Re z\ge0),\\
       |F(\theta,w)|&\le M_0
                 &&\left(\Re w\ge0,\quad
                 |\theta|\le\frac1{4|D_1+\sqrt w|}\right).
 \end{split}                                                       \tag{FS7}
\]
Both are holomorphic on the indicated interiors and continuous on the finite boundaries. These are the disk arguments of (AC3) and (AF2) before any Taylor cancellation. For the first bound, writing \(\tau=\tau_1+i\tau_2\) and \(\psi_m=\pi/(2\alpha_m)\), one has
\(\tan\psi_m(\tau_1-D_0|\tau|^2)\ge|\tau_2|\). The real disk of radius \(|\tau_2|\) perpendicular to \(e(\lambda_m)\) at its real center has normal coordinate at least
\(\sin\psi_m\,\tau_1-\cos\psi_m|\tau_2|\ge D_0\sin\psi_m|\tau|^2\), with \(\sin\psi_m\ge1/2\). For the second bound use \(\tau_1-|\tau_2|\ge D_1|\tau|^2\). The total perturbation of the real and imaginary parts by the complex angle is at most \(2|\tau|^2\), leaving normal clearance at least \((D_1/\sqrt2-2)|\tau|^2\) from the tangent plane on the new perpendicular disk. All points are within \(4|\tau|\) of \(P\), so the quadratic graph bound leaves a positive fluid collar in both cases. The real wave continuation (AC4) uses only the value and first derivatives of \(\partial_x V\) on these disks and is bounded by \(10B\). The local holomorphy for the moving complex angle is proved by the shrinking-disk argument of (AF2). Neither this argument nor propagation of a real interior bound by §3 of **sp12-farfield** uses (BG2).

Under the map for \(g_m\), the two actual endpoints and the connecting real interval correspond to
\[
        x_{jv}=(D-D_0+(2j+v)^{1/3})^{\alpha_m},
         \qquad 0\le v\le1,\qquad I_j=[x_{j0},x_{j1}].
\]
By (FS1) these disjoint intervals are positive and
\[
               \tfrac18 j^{\alpha_m/3}\le x_{jv}
                                     \le8j^{\alpha_m/3}.         \tag{FS8}
\]
Here \(2<\alpha_m<3\) and the base in the power is between \(j^{1/3}/2\) and \(2j^{1/3}\). The sign condition gives a real zero in each chosen interval. More generally, if the product in (FS2) is at most \(\delta_j^2\), \(\delta_j\ge0\), there is a point \(x_j\in I_j\) with \(|g_m(x_j)|\le\delta_j\). For matching signs take the smaller endpoint magnitude. For opposite signs take a zero. One may also use any certified such pointwise residual on the interval.

Define the separation and cost numbers
\[
 \begin{split}
    \Delta_{mj}&=\prod_{l\in\mathcal J_m,\ l\ne j}
          \min_{x\in I_j,\ y\in I_l}\frac{|x-y|}{x+y},\\
    \eta_m&=\sum_{j\in\mathcal J_m}
                       \frac{\delta_j}{M_0\Delta_{mj}},\qquad
     R_m=\frac{(m+1)^2}{256},\\
    S_m^{\rm eff}
       &=\min\left\{\sum_{j\in\mathcal J_m}j^{-\alpha_m/3},
                 \frac8{R_m}\log^+\frac1{4\eta_m}\right\}.
 \end{split}                                                       \tag{FS9}
\]
Here \(\log^+a=\max(0,\log a)\), the second entry is infinite for \(\eta_m=0\), and an empty product is one. Each separation is positive and given by the two closest endpoints in the two intervals. One can discard a poorly measured pair before taking the products.

For \(B_m(z)=\prod_{j\in\mathcal J_m}(z-x_j)/(z+x_j)\) we have
\[
                  |g_m(z)|/M_0\le
                        (1+\eta_m)|B_m(z)|+\eta_m .              \tag{FS10}
\]
Indeed sum the cardinal functions obtained by deleting factor \(j\) from \(B_m\), dividing by the remaining product at \(x_j\), and multiplying by \(g_m(x_j)/M_0\). This interpolant has norm at most \(\eta_m\) on the half-plane. Subtract it from \(g_m/M_0\), divide by the finite product and use the maximum principle in disk coordinates, as in (AC5). No smoothness of \(g_m\) at infinity or full vanishing of a jet is needed.

Pass to the common radial variable by
\[
           z=(1+\sqrt w)^{\alpha_m},\qquad
                     \Re w\ge0,\quad |w|\le R_m .
\]
In this half-disk we have \(\Re z\ge\Re w\), and \(|z|\le2(1+(m+1)/16)^2\le x_j/2\) for every selected \(j\). Indeed
\(\alpha_m-2=2\arcsin(\sin^2\lambda_m)/(\pi/2-\arcsin(\sin^2\lambda_m))\le4\lambda_m^2\le(m+1)^{-2}\).
With \(u=1+\sqrt w\) the extra rotation of \(u^2\) has size at most \(\pi/(4(m+1)^2)\), and the corresponding loss in real part before multiplication by \(|u|^{\alpha_m-2}\ge1\) is at most
\(\pi(1+(m+1)/16)^2/(4(m+1)^2)<1\).
Use \(\Re u^2=1+2\Re\sqrt w+\Re w\). The upper bound follows by \(|u|^{\alpha_m-2}\le2\) and (FS1), (FS8). All powers are principal, so \(g_m(z)=F(\lambda_m,w)\). For the Blaschke factors
\[
       \log\left|\frac{z+x_j}{z-x_j}\right|
         \ge\frac{2x_j\Re z}{x_j^2+|z|^2}
         \ge\frac{\Re w}8\,j^{-\alpha_m/3}.
\]
If \(0<s\le S_m^{\rm eff}\), (FS9) ensures \(\eta_m\le\frac14 e^{-s R_m/8}\). Together with (FS10) this proves
\[
          |F(\lambda_m,w)|\le 2 M_0 e^{-(s/8)\Re w}
                          \qquad (\Re w\ge0,\ |w|\le R_m).       \tag{FS11}
\]

## 3. Recovering angular information without a minimum gap assumption on the selected set

Let \(A=8(D_1+1)\) in this section only. For the \(K\) chosen directions write \(\theta_j=\lambda_{m_j}\). At step \(0\le l<K\), for each remaining index \(i\in\{m_{l+1},\ldots,m_K\}\) use the normalized divided difference
\[
   G_{l,i}(w)=
    \frac{F[\theta_1,\ldots,\theta_l,\lambda_i\mid w]}
               {2M_0\,[A(1+w)^{1/2}]^l}.
                                                                    \tag{FS12}
\]
The brackets mean the ordinary order-\(l\) Newton divided difference in \(\theta\), with \(w\) held fixed. The symbol \(i\) here is the direction number itself. Every angle inside the brackets is at most \(\lambda_i\). On the half-disk \(|w|\le R_i\), (FS1) gives
\[
        D_1+\sqrt{R_i}\le(i+1)/8,\qquad
        \lambda_i\le \tfrac12 \rho(w),\qquad
                  \rho(w)=1/(4|D_1+\sqrt w|).
\]
The contour integral on \(|\theta|=\rho(w)\) with denominator the product of the \(l+1\) linear factors therefore bounds the numerator by
\(2M_0(2/\rho(w))^l\). Since \(2/\rho(w)\le A |1+w|^{1/2}\), we have \(|G_{l,i}|\le1\). This bound is uniform in \(l\) even for a list with arbitrarily small angular gaps. The divided difference is holomorphic in \(w\) inside the half-disk, continuous up to its finite boundary.

For the induction put
\[
         R_i^{(l)}=(1-l/(2K))R_i,\qquad
         a_0=s/8,\quad
         a_{l+1}=a_l-\frac{2048 K}{\pi}
                 \frac{\log(16(m_{\min}+1)^2)}{(m_{\min}+1)^2}.
\]
We prove
\[
             |G_{l,i}(w)|\le e^{-a_l\Re w}
                          \qquad(|w|\le R_i^{(l)},\ \Re w\ge0).
                                                                    \tag{FS13}
\]
It suffices to consider \(a_l>0\), since the unconditional unit bound handles nonpositive exponents. The initial step is (FS11). With \(p=m_{l+1}>i\) for any remaining \(i\) after the next step, the divided difference identity gives
\[
       G_{l+1,i}
          =\frac{G_{l,i}-G_{l,p}}
              {(\lambda_i-\lambda_p)A(1+w)^{1/2}}.
\]
The two old bounds hold on the same half-disk \(|w|\le R_i^{(l)}\) since \(R_p\ge R_i\). We have \(\lambda_i-\lambda_p\ge\pi/[12(i+1)(i+2)]\ge1/[8(i+1)^2]\). Thus
\[
           |G_{l+1,i}|\le
             \min(1,\ 16(i+1)^2 e^{-a_l\Re w})
                              \quad(|w|\le R_i^{(l)}).
\]

For \(R=R_i^{(l)}\) the function
\[
               \omega_R(w)=\frac4\pi\Re\arctan(w/R)
\]
is harmonic on the half-disk, has values zero on its open diameter and one on the open circular arc. Use the analytic branch at zero. This follows, for example, by the formula for the real part of the arctangent with positive denominator \(1-|w/R|^2\). It takes values between zero and one and satisfies
\[
                \omega_R(w)\le\frac4\pi\frac{\Re w}{R-|w|}
                              \qquad(|w|<R).
\]
For the last inequality integrate the derivative of the arctangent along the horizontal segment from \(i\Im w\) to \(w\), where the derivative modulus is at most \(1/(R-|w|)\). Applying the subharmonic maximum principle gives
\[
        \log|G_{l+1,i}(w)|+a_l\Re w
                        \le\log(16(i+1)^2)\,\omega_R(w).
\]
The two corner limits cause no problem because the left side has upper limit at most zero there by the unit bound and \(\Re w\to0\). On \(|w|\le R_i^{(l+1)}\) we have \(R-|w|\ge R_i/(2K)\). Use monotonicity of \(\log(16x^2)/x^2\) for \(x\ge1\). This gives exactly the stated subtraction in \(a_{l+1}\), proving (FS13). The angular division loss depends on the smaller remaining direction number, which has its own sufficiently large half-disk even if the other number is arbitrarily larger.

Now fix \(|w-1|\le1/4\). This disk fits in all \(R_i^{(l)}\) by (FS1). Every Newton coefficient through order \(K-1\), taken at the corresponding \(i=m_{l+1}\), is bounded in modulus by
\[
                 2M_0 [A|1+w|^{1/2}]^l e^{-3\sigma/4}.
\]
If \(a_K\le0\) use the unit bound, and otherwise all \(a_l\ge a_K=\sigma\). For \(|\theta|\le t_*/64\), both \(|\theta|\) and all the chosen \(\lambda_i\) are at most \(t_*/64\). Therefore
\[
         A|1+w|^{1/2}|\theta-\lambda_i|
                              \le 12(D_1+1)t_*/32=3/8 .
\]
The Newton remainder of order \(K\) has the same product bound without the exponential by the divided difference contour at the additional angle \(\theta\), using continuity when angles coincide. The finite geometric sum and the remainder give
\[
                 |F(\theta,w)|\le
                   4M_0\left(e^{-3\sigma/4}+(3/8)^K\right).
                                                                    \tag{FS14}
\]
The complex polydisk \(|T-t_*|,|S|\le t_*^2/1024\) maps into this patch by
\(\tau=(T^2+S^2)^{1/2},\ \theta=\arctan(S/T),\ w=(1/\tau-D_1)^2\), using the bounds after (AF3), in particular \(|\theta|\le4t_*/1024\). Thus (FS14) holds for the analytically continued normal derivative there. The real mirror difference has zero Cauchy value and twice that derivative on the plane. Its spherical Cauchy formula in §2 of **sp12-farfield** gives
\[
                 \sup_{B_r(Y_0)}|\Re\mathcal W|
                                   \le M_{\rm path}d_*.
\]
Indeed the formula costs \(2r\) times the bound (FS14), and \(M_{\rm path}\) itself is already an upper bound. The lifted harmonic ball argument of §3 of that chapter gives \(C_r^2 M_{\rm path}d_*^{\,2^{-J}}\) on the last balls and its multiple \(8e^{r/2}/r\) for the radial derivative on the sphere. The outgoing identity
\[
   \frac{\mathcal E^2}{16\pi^2}
        =\int_{|X|=R}
              \big(\Re\mathcal W\,\partial_\nu\Im\mathcal W
                   -\Im\mathcal W\,\partial_\nu\Re\mathcal W\big)\,dS
\]
then proves (FS4). This propagation uses only the one real projection and the bound for the full complex wave, with the actual common incident plane cancelling from \(\mathcal W\).

## 4. A prefix with exact or noisy endpoint products

Suppose all the pairs \(1\le j\le n\) of the original schedule are physically observed, and that
\[
              \partial_x V(X_j^0)\partial_x V(X_j^1)\le\epsilon^2
                                \qquad(1\le j\le n)
\]
for \(\epsilon\ge0\). Only the high-index part of that prefix will be used. Define
\[
      T=\min\{n,\log^+(1/\epsilon)\},
      \quad T=n\text{ for }\epsilon=0.
\]
There are \(C,c>0\), depending only on the stated priors and fixed schedule shift, for which
\[
                          \mathcal E\le C(1+T)^{-c}.               \tag{FS15}
\]
In particular the exact prefix gives an algebraic rate in \(n\) without any Taylor assumption.

For the proof let \(T\) be sufficiently large and use integer \(m\) with
\[
               (\log T)/12\le m\le(\log T)/6 .
\]
These are eventually above \(m_0\). Use just the indices of that progression in \([T/2,T]\). Their count is between \(cT/2^m\) and \(CT/2^m\) by its spacing \(2^{m+1}\). Since \(\alpha_m\le\alpha_0<9/4\), their mass is at least
\[
                 c T^{1/4}/2^m
                           \ge c T^{1/4-(\log2)/6}.
\]
For two distinct indices the intervals \(I_j\) are separated in the relative metric of (FS9) by at least \(c/T\). Indeed on this range the derivative of
\(u\mapsto(D-D_0+u^{1/3})^{\alpha_m}\) is bounded below by \(cT^{\alpha_m/3-1}\), the two \(u\)-intervals have gap at least one, and the transformed coordinates are bounded above by \(C T^{\alpha_m/3}\). Thus, taking \(\delta_j=\epsilon\),
\[
     \eta_m\le C T\epsilon\,(CT)^{C T/2^m}\le e^{-T/2}
\]
for large \(T\), since \(2^m\ge T^{(\log2)/12}\). The effective masses therefore all exceed \(\lfloor(\log T)/20\rfloor\) for sufficiently large \(T\), using \(R_m=O(\log^2 T)\). There are at least that many distinct usable directions. Equation (FS5) proves (FS15), for instance with \(c=(3/2560)2^{-J}\), enlarging \(C\) on the bounded initial range using the same wave bound and flux. The explicit test (FS4) or (FS6) does not require waiting for this asymptotic regime.

## 5. Scope of the finite test

On any fixed compact family of smooth legal crossings with the prescribed tangent and exposure at the limit, the chart, exterior paths, radius choices and local field bounds can be made uniform by local compactness and finite covers as in the proof of (AF1). Equivalently one can impose the displayed priors directly. If, on a sequence in such a family, for every fixed integer \(H\) there are eventually \(H\) directions each with effective mass at least \(H\), the complete complex far-field differences tend to zero. The chosen directions may change arbitrarily with the material and with \(H\). There is no requirement that a fixed angle survive in a limiting list.

In particular near-divergence of the weights on increasingly many distinct directions cannot be attained within these common priors while retaining any fixed positive far-field discrepancy. If a material limit remains admissible and a positive volume difference is preserved, exact equality in the limit would follow by continuity of the true far fields. The estimate supplies no such sequence or positive-volume compactness. On a single direction a nonzero analytic function of both mirror variables can vanish on the whole ray. The count over distinct angles is essential to this argument. The exact attainment with bounded limiting angular mass in (AT1) is consistent with the finite test. Finally, even a large block of consecutive late rows need not have the required effective mass. The sufficient condition is measured by (FS9), which also records the cost of replacing exact signs by small residuals.
