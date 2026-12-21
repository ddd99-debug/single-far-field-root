# Exact attainment of the angular atom bound on one physical material

## 1. Statement and normalization

Use the real projection \(\eta=1\), the physical geometry of **sharp-end**, the rounded pairs (Z1) of **direct-joint** and the critical-order budgets of **sp11-budget**. The construction below uses the uniform profiles of (BG10)–(BG17) and replaces the joint interpolator. It retains all the conclusions of **sp11-joint** for a newly fixed common set of scales and the whole schedule (Z1), including \(m=0\). It adds true readings on a sparse central ray. For each resulting material, with \(b_k\) and \(W_m^\#\) as in **sp12-center-v2**,
\[
        0<b_0=\inf_{k\ge0} b_k
             =2^{1/3}\lim_{m\to\infty} W_m^\#
             =2\pi\kappa^2,\qquad \kappa=\delta r>0 .             \tag{AT1}
\]
Here \(W_m^\#\) counts both scheduled endpoints with weight one each. One obtains the same limit on counting **all** real zeros with multiplicity in all the schedule intervals on these rays. The prefix is fixed in advance. One value of the common start is used in (Z1). There are no further deletions in any direction.

In particular the coefficient of the selected zeros in (AC10) cannot be increased even with the strict arc, a real analytic open exposed side, the physical double eigenvalue and all real mirror jets imposed together. The strict inequality at a fixed finite center in (AC20) is compatible with (AT1). Our construction keeps a nonmatching real arc and a separate reflected-wall failure. No equality of far fields is asserted.

We recall the schedule and all constants needed to handle the small spacings. Put
\[
  \lambda_m=\frac{\pi}{12(m+1)},\quad c_m=\cos\lambda_m,\quad
  \gamma_m=\sin\lambda_m,\quad a_m=\frac{c_m}{\gamma_m},\qquad
  N=\lceil e^{M_0^2}\rceil,\qquad
  I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
\]
The integer \(N\) in this chapter is the angular schedule start, independent of the horizon used in (BG5). For \(i=(n,m)\), \(n\ge N,\ m\in I_n\), the ideal coordinates and the two actual endpoints are
\[
 \begin{split}
    t_i&=a_m\sqrt n,\quad s_i=\sqrt n,\quad R_i=\sqrt n/\gamma_m,
                          \quad w_i=n,\\
    \rho_{iv}&=\kappa[D+(2j_i+v)^{1/3}],\qquad
    w_{iv}=\gamma_m^2\rho_{iv}^2,\quad v=0,1 .
 \end{split}
\]
Here \(D\) is the fixed physical schedule shift. The nearest-index rule and estimate (Z1) give \(w_{i1}>w_{i0}\) and \(|w_{iv}-n|\le C\kappa^3 n^{-1/4}\), uniformly for \(0<\kappa\le1,\ \kappa D\le1\) and sufficiently large \(N\). We add central indices \(i=(\mathrm c,h)\), \(h=1,2,\ldots\), with
\[
                R_i=\rho_h=N2^h,\qquad
            (t_i,s_i)=(\rho_h,0),\qquad w_i=0 .                   \tag{AT2}
\]
They have just one reading each. They are distinct from all oblique nodes. These variables are Kelvin test coordinates. The physical points for radius \(\rho\) and direction \(e\) are \(P+\kappa e/\rho\) in model units at wave number one.

In the harmonic tests keep the notation of (Z3),
\[
 \begin{split}
  W_G(t,x,s)&=-\partial_x[x\,\operatorname{avg}_{S^2}
                             G(t+i x\omega_1,s+i x\omega_2)],\\
  \mathcal B G(t,s)&=\partial_x D_{\rm ang} W_G(t,0,s),\\
  \mathcal B&=t^5(\partial_t^2+\partial_s^2)^3
                  +\sum_{j=1}^5 t^{j-1} B_j(\partial_t,\partial_s).
 \end{split}                                                       \tag{AT3}
\]
Here \(D_{\rm ang}=\Omega(\Omega^2+1)(\Omega^2+4)\), \(\Omega=t\partial_x-x\partial_t\), and the \(B_j\) are homogeneous constant-coefficient operators of order \(j\) or zero, by the harmonic recursion in (Z3). The average will use the deformed contour of (P37). The actual corrected observation before multiplication by \(\rho^3\) is
\[
       \mathcal V_G(t,s)=\mathcal B G(t,s)+
          \int_0^1 L_\rho(v)v^{-3}\mathcal B G(t/v,s/v)\,dv,
                   \qquad \rho=\sqrt{t^2+s^2},                  \tag{AT4}
\]
with \(L_\rho\) of (D7). For general harmonic tests one uses \(\partial_x D_{\rm ang} W(t,0,s)\) in place of \(\mathcal B G\). All actual readings use positive \(\rho\).

## 2. Interpolation of critical type and the full wedge estimate

Fix \(B>\sqrt2 L+10\) for \(L=20\), the common face coefficient \(C_{\rm face}\) of (D23) with (BG17), and set
\[
 \begin{split}
   T&=t+B,\qquad Z=T^2,\qquad w=s^2,\qquad
   A=2\pi,\qquad E(t,s)=\exp[-A(Z+w)-K H_{\rm an}(Z)],\\
   z_i&=(t_i+B)^2,\qquad d(Z)=(1+Z)^{1/4},\qquad d_i=d(z_i),\\
   \Lambda_i(Z)&=\exp[-(d(Z)-d_i)^2],\\
   b_0^{\rm int}(w)&=\left(\frac{\sin\pi w}{\pi w}\right)^2,
   \qquad b_1^{\rm int}(w)=\pi w b_0^{\rm int}(w).
 \end{split}                                                       \tag{AT5}
\]
The superscript distinguishes the two interpolation functions from the angular atoms. The fourth root uses its principal branch. Here \(K\) is a fixed positive multiplier, chosen below, and \(H_{\rm an}\) is (BG12). At each joint index take two real coordinates \(y_{i,0},y_{i,1}\), and at each central index one coordinate \(y_{i,0}\). Use their ordinary unweighted \(\ell^2\) norm on this countable set. Write
\[
     H_y(Z,w)=\sum_{i,l} y_{i,l}\Lambda_i(Z)b_l^{\rm int}(w-w_i),
                     \qquad G=E H_y .                            \tag{AT6}
\]
Only the existing coordinates are summed. All constants will be independent of a later increase of \(N\), of the frequency parameter in the admitted range, and of the normalized profiles of **sp11-budget**.

For \(\Re Z\ge-1/2\) one has
\[
     |H_y(Z,w)|\le C\|y\|_2\log(e+|w|)
                  \exp\big[2\pi|\Im w|+|\Im d(Z)|^2\big].        \tag{AT7}
\]
Indeed the interpolation functions are bounded by
\(C e^{2\pi|\Im w|}/(1+|w|)\). For the oblique part use Cauchy–Schwarz, \(|\Lambda_i(Z)|=\exp[-(\Re d(Z)-d_i)^2+(\Im d(Z))^2]\), and
\[
        \sum_{n\ge N}\frac{|I_n|}{(1+|w-n|)^2}
                              \le C\log^2(e+|w|).
\]
For the sum, split at \(2|w|+2\), using the summable inverse squares near the real part and the tail \(C\log(e+n)/n^2\) above the split. For central indices the numbers \(d_i\asymp\sqrt{\rho_h}\) are separated uniformly, so the sum of the squared real Gaussians is bounded. This proves (AT7), also giving locally normal convergence by applying it to tails of \(y\). The bound with an adjusted constant holds for any fixed number of derivatives in \(w\) and \(Z\) on \(\Re Z\ge0\) at the arguments used below, by Cauchy on fixed small disks. In fact \(|d'|\le C(1+|Z|)^{-3/4}\) there, so the change of \(|\Im d|^2\) is bounded on these disks.

For the shifted wedge \(\mathcal C_L=\{|x|\le t+\sqrt2 L\}\), use the deformed average of (P37) rather than the ordinary circle. For \(x\ge0\), write \((\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)\) with \(0\le h\le1\). Move \(\varphi\) to \(\varphi+i\chi\), where \(\sinh\chi=\sin\varphi\), including the bounded differential factor. The new variables
\[
        T'=T+i xh\cos(\varphi+i\chi),\qquad
        s'=s+i xh\sin(\varphi+i\chi)
\]
satisfy, for \(X=xh\),
\[
     \Re (T')^2-2(\Im s')^2
          =T^2-X^2+2X(T-X)\sin^2\varphi>0,\qquad |T'|\asymp T .
\]
The last comparison uses \(\Re T'=T+X\sin^2\varphi\) and \(X\le T\). Consequently at \(Z=(T')^2,\ w=(s')^2\),
\[
       -2\pi\Re(Z+w)+2\pi|\Im w|
           \le -2\pi\big(|\Re s'|-|\Im s'|\big)^2.               \tag{AT8}
\]
This is the reason the Gaussian coefficient in (AT5) can be exactly \(2\pi\) despite the double cardinal conditions. If \(|s|\) is larger than a sufficiently large constant times \(T\), the right side is at most \(-c s^2\).

The extra factor in (AT7) costs only \(e^{CT}\), because \(|d(Z)|^2=O(T+1)\). At large \(T\) the factor involving \(H_{\rm an}\) gives \(e^{-cK\Phi(T)}\) by (BG15), with \(\Phi\) as in (BG10). At bounded \(T\) use the uniform compact bound. As in (BJ3), choose \(K\) at this step so that the total decay exceeds \((C_{\rm face}+3)\Phi(R)\) in the exponent, up to a uniform additive constant, for \(R=|(t,x,s)|\). For \(|s|\le C T\) use \(\Phi(R)\le C'(1+\Phi(T))\), and otherwise \(-c s^2\) absorbs the weight by (BG11). The bounds also hold on complex coordinate disks of radius \(c'/(1+R)\) at a bounded cost since \(Z,w\) change by \(O(c')\) and \(H_{\rm an}'\) is bounded there by (BG14) or compactness. Taking \(c'\) small ensures \(\Re Z\ge-1/2\).

The contour agrees at small \(x\) with the original average by deformation and periodicity. As in (P37), it gives the harmonic even continuation, using evenness for negative \(x\), across an open neighborhood of the closed wedge. Real data give real functions. Cauchy estimates, including the outside derivative in (AT3), therefore give
\[
         |\partial^\beta W_G|\le C_\beta\|y\|_2
                           e^{-(C_{\rm face}+2)\Phi(R)},\qquad
              \mathcal L(W_G)\le C\|y\|_2,                       \tag{AT9}
\]
where \(\mathcal L\) is the integral on the two faces of the value and gradient with weight \(e^{C_{\rm face}\Phi}\). The absorbed polynomial factors are uniform for fixed \(\beta\). We increase \(K\) at this same step if needed for the pole estimate in §6.


## 3. Static rows including all six derivatives

Let \(E_0=\mathcal B E\) and \(A_{\rm eff}(Z)=A+K H_{\rm an}'(Z)\). Along an oblique row use
\[
                s=\sqrt w,\quad t=a_m\sqrt w,\quad
                Z=(t+B)^2,\quad |w-n|\le2 ,
\]
with the positive-real branch. On the central row use \(s=0,\ t=\rho_h\). The estimates for \(E\) below apply also at \(t_v=t/v,\ s_v=s/v,\ 0<v\le1\), with \(T_v=t_v+B,\ Z_v=T_v^2\) and scale \(R_i/v\). In particular
\[
      (E_0/E)(t_v,s_v)=
           t_v^5\big[4T_v^2 A_{\rm eff}(Z_v)^2+4 A^2s_v^2\big]^3
                   +O((R_i/v)^9),\quad
             |E_0/E|\asymp (R_i/v)^{11}.                         \tag{AT10}
\]
To check the noncancellation without making \(A\) large, observe that on the positive real axis \(H_{\rm an}'(Z)>0\) by (BG12). It is uniformly bounded for large positive \(Z\). On the indicated disks \(|\arg Z_v|\le C/n\) and \(|H_{\rm an}''|\le C/|Z_v|\) by (BG14). Thus the real part of \(A_{\rm eff}\) is at least \(A/2\) and the imaginary part is \(O_K(1/n)\) for large \(N\) uniformly including the dilations. Furthermore \(|t_v|\asymp R_i/v\) and the two squared terms have small arguments. All derivatives of \(\log E\) from order two through six are bounded by (BG14) and the chain rule as in (BJ5). The order-six term with six first logarithmic derivatives gives the displayed main term, and every other term loses at least two powers of the scale. This proves (AT10).

On an oblique row put
\[
    r_i=\frac{A^2 n}
        {(t_i+B)^2 A_{\rm eff}(z_i)^2+A^2 n},
    \qquad
    0\le r_i\le\gamma_m^2\le r_*=\sin^2(\pi/12).
\]
The inequality uses \(A_{\rm eff}(z_i)\ge A\). Put \(r_i=0\) on a central row. With \(D_w=\partial_w\), define
\[
        Q(D_w)=(D_w/(2\pi))^2-2D_w/(2\pi),\qquad
                   M_i(D_w)=(1+r_i Q(D_w))^3 .                  \tag{AT11}
\]
We evaluate the static normalized row \(F_i(w)=\mathcal B G(t,s)/E_0(t,s)\) on the above disk, or the single value \(F_i\) on a central row. For later use set
\[
        D_{ij}=\frac{\exp[-c(d_i-d_j)^2]}{1+|w_i-w_j|},
\]
with a sufficiently small fixed \(c>0\), here indexing the two rows or blocks by \(i,j\). All matrix estimates allow either existing component within each block.

The contribution to \(F_i\) of one coordinate \(y_{j,l}=1\) is
\[
        \Lambda_j(z_i)\,M_i(D_w)b_l^{\rm int}(w-w_j)
                        +O(\epsilon_i D_{ij}),                  \tag{AT12}
\]
where on a central row the displayed term is evaluated at \(w=0\). One may take \(\epsilon_i=n^{-1/2}\) on oblique rows and \(\epsilon_i=R_i^{-1}\) on central ones, for all sufficiently large starts. On oblique rows the error and its first two \(w\)-derivatives satisfy the same bound on \(|w-n|\le1\).

Here is the detailed estimate. On the row disk,
\[
 |Z-z_i|\le C R_i^2/n,\qquad
 |d(Z)-d_i|\le C R_i^{1/2}/n
                 \le C n^{-3/4}\log^{2/5}(e+n),
\]
since \(R_i\le C\sqrt n\log^{4/5}(e+n)\). The corresponding differences are zero on a central row. Thus
\[
 \begin{split}
   |\Lambda_j(Z)-\Lambda_j(z_i)|
       &\le C|d(Z)-d_i|e^{-c(d_i-d_j)^2},\\
   |\partial_Z^a\Lambda_j(Z)|
       &\le C_a R_i^{-3a/2}e^{-c(d_i-d_j)^2}\qquad(0\le a\le6).
 \end{split}
\]
For the second line apply Cauchy on \(Z\)-disks of radius \(c' R_i^{3/2}\), where \(d\) changes by \(O(1)\). For the first line use the derivative of the Gaussian in its scalar argument, absorbing its polynomial factor by reducing \(c\). The functions \(b_l^{\rm int}(w-w_j)\) and their needed derivatives have bound \(C/(1+|w_i-w_j|)\) there.

In a term of (AT3), after removing \(E\), each derivative can cost at most \(C R_i\). If any derivative lands on \(\Lambda_j\), the above estimates give an additional factor \(O(R_i^{-3/2})\) compared to that power count. This includes derivatives of \(Z\), since a differentiation of \(Z\) costs at most \(C R_i\), and its second derivative only a constant. All terms of order \(j'\le5\) in (AT3) cost at most \(C R_i^{2j'-1}D_{ij}\). For the order-six term, keeping the full first-derivative contributions from \(E\) and the first derivatives of \(w=s^2\) on the interpolation functions gives precisely
\[
        t^5\Lambda_j(Z)
          [\,4 T^2 A_{\rm eff}(Z)^2+4w(D_w-A)^2\,]^3
                             b_l^{\rm int}(w-w_j)
\]
after division by \(E\). **In this expression the coefficients are frozen before expanding the cube**, so \(D_w\) acts only on the interpolation function. Differentiating any such coefficient in the actual product rule corresponds to a higher derivative of \(\log E\) or a second derivative of \(w\), losing at least two powers of \(R_i\). Dividing by (AT10) leaves
\[
        \Lambda_j(Z)
          \left(1+\frac{A^2 w}{T^2 A_{\rm eff}(Z)^2+A^2 w}
                                    Q(D_w)\right)^3 b_l^{\rm int}(w-w_j)
\]
up to \(O(R_i^{-3/2}D_{ij})\), with the same frozen-coefficient convention. The scalar fraction differs from \(r_i\) by \(O(1/n)\) on an oblique disk, since its denominator has magnitude comparable to \(R_i^2\), the relative change of \(T^2\) is \(O(1/n)\), and (BG14) bounds the variation of \(H_{\rm an}'\) by \(O(1/n)\). It is zero on the central row. The bounds on \(d(Z)\) finish (AT12). Cauchy on the larger disk supplies the derivative bounds for the entire row error.

Use the following normalized two-component observations of a function \(F_i\) on a joint row:
\[
     \left(F_i(w_{i0}),
          \frac{F_i(w_{i1})-F_i(w_{i0})}{\pi(w_{i1}-w_{i0})}\right).
                                                                    \tag{AT13}
\]
By (AT12), the disk estimates and (Z1), each block is given by the value and \(1/\pi\) times the derivative at \(w=n\) of the leading expression in (AT12), up to \(C n^{-1/4}D_{ij}\) in each entry. Indeed integrate the first derivative between the two real points and use the second derivative estimate. This does not require a uniform positive lower bound on their spacing. The central row is a single observation and has the error of (AT12).

## 4. Norm estimate for the infinite static matrix

### 4.1. Separation in the \(Z\) variable

We show that the matrix in the preceding paragraph differs in \(\ell^2\)-operator norm by \(o(1)\), as \(N\to\infty\), from its leading blocks **within each fixed oblique direction**, together with the identity on central indices. All error entries on oblique rows carry the factor \(C n^{-1/4}\). The leading entries themselves are bounded by \(C D_{ij}\) by (AT11)–(AT12). Here are row and column bounds for these comparisons.

For two oblique rows \(i=(n,m),j=(n',m')\) where
\[
                 |d_i-d_j|>\log(e+n+n')
\]
the Gaussian in \(D_{ij}\) gives \(O_P((e+n+n')^{-P})\) for every fixed \(P\). These parts have vanishing row and column sums after summing the logarithmic multiplicities. On the remaining part, let \(L_n=\log(e+n)\) in this paragraph. Then for a fixed exponent \(C\)
\[
   c n/L_n^C\le n'\le C n L_n^C,\quad
      m'\le C L_n^{4/5},\qquad
       |a_m^2 n-a_{m'}^2 n'|\le C n^{3/4}L_n^C .                \tag{AT14}
\]
For detail, \(d_i\asymp (m+1)^{1/2}n^{1/4}\), since \(a_m=\cot\lambda_m\asymp m+1\). The maximum of \(d_i,d_j\) grows at least like \(\max(n,n')^{1/4}\), hence the near condition makes them comparable. This gives \(\max(n,n')\le C\min(n,n')\log^C(e+\min(n,n'))\) and comparability of the logarithms. Next \(z_i=d_i^4-1\) and \(z_j=d_j^4-1\), so \(|z_i-z_j|\le C n^{3/4} L_n^C\). Subtract the fixed shifts \(B\) in their square roots to obtain (AT14).

If \(m'\ne m\), the derivative of \(\cot(\pi/[12(m+1)])\) as a real function of \(m\ge0\) is bounded below by a positive constant. Thus \(|a_m^2/a_{m'}^2-1|\ge c/L_n^C\), and (AT14) gives \(|n-n'|\ge c n/L_n^C\). For each \(m'\) at most \(C n^{3/4}L_n^C\) integers \(n'\) are eligible by the same inequality. Their total row sum, including all \(m'\ne m\), is therefore at most \(C n^{-1/4}L_n^C=o(1)\). Symmetry gives the same column estimate. For \(m'=m\) the row sum on the near part is at most \(C L_n\) by summation of \((1+|n-n'|)^{-1}\). Hence the errors multiplied by \(n^{-1/4}\) have vanishing row and column sums, using (AT14) also for the column sums.

For an oblique and a central index compare \(d_i\) with \(d_{(\mathrm c,h)}\asymp\sqrt{\rho_h}\). Outside the distance \(\log(e+n+\rho_h)\) use the same rapid decay. Inside it, comparability gives
\[
      c \rho_h^2/\log^C(e+\rho_h)\le n\le C\rho_h^2,\qquad
        |a_m^2 n-\rho_h^2|\le C\rho_h^{3/2}\log^C(e+\rho_h).
\]
Thus each central row meets at most \(C\rho_h^{3/2}\log^C(e+\rho_h)\) oblique indices there, each carrying a factor \(1/(1+n)\). The sum tends uniformly to zero. Conversely, at fixed oblique row there are boundedly many comparable \(\rho_h\) by geometric spacing, and their total is \(O(1/n)\). Off-diagonal central blocks have Gaussian bound \(Ce^{-c\max(\rho_h,\rho_{h'})}\) by that spacing. Their diagonal leading entry is one by (AT5), (AT11) at \(r_i=0\) and (AT12). The diagonal errors tend to zero. The row and column estimates prove the asserted \(o(1)\) norm by the Schur test, or directly by weighted Cauchy–Schwarz for each row and then summing over rows.


### 4.2. The same-direction matrix at exact type

It remains to control, for each fixed direction \(m\), the samples at integral \(w=n\) of
\[
   \sum_{n',l}
       e^{-(d_{(n,m)}-d_{(n',m)})^2}
               y_{(n',m),l}\ M_{(n,m)}(D_w)b_l^{\rm int}(w-n') ,
\]
using the value and the derivative divided by \(\pi\). The part from the constant term one of \(M_i\) is exactly the identity: the two interpolation functions have the prescribed jets at zero and double zeros at all other integers.

We first ignore the Gaussian factor and use all integers as a convolution calculation. For \(j=1,2,3\), the map from two \(\ell^2(\mathbb Z)\) sequences to the value and \(1/\pi\) times the derivative at all integers of
\[
        Q(D_w)^j\sum_{\nu\in\mathbb Z}
              [y_{\nu,0}b_0^{\rm int}(w-\nu)
                    +y_{\nu,1} b_1^{\rm int}(w-\nu)]
\]
has norm at most \(\tfrac32(\sqrt5)^j\). To see this start with finite data and use the Fourier transform \(\widehat g(\xi)=\int g(w)e^{-i\xi w}dw\). The transforms of the two interpolants are \((1-|\xi|/(2\pi))_+\) and \(-\tfrac i2\operatorname{sgn}\xi\) on \((-2\pi,2\pi)\), zero outside. The first identity follows from convolution of rectangles for the squared sinc and the second from multiplication by \(\pi w\), or by weak differentiation of the continuous triangle. Both transforms are integrable, so their values at endpoints do not matter. Inverting at integers folds the two intervals onto \(\xi=2\pi t,\ 0<t<1\) and \(\xi=2\pi(t-1)\). Let \(a,b\) denote the two \(1\)-periodic Fourier polynomials of the input, using the sign \(-2\pi i \nu t\). Before applying the differential operators the two contributions are
\[
          U_+=(1-t)a-\tfrac i2 b,\qquad U_-=ta+\tfrac i2 b .
\]
The symbols for \(Q\) are \(q_+=-t^2-2it\) and \(q_-=-(1-t)^2+2i(1-t)\). The output Fourier polynomials or \(L^2\) functions are
\[
          q_+^j U_+ +q_-^j U_-,\qquad
             2it q_+^j U_+ -2i(1-t) q_-^j U_- .
\]
The two diagonal matrix entries are bounded by \((\sqrt5)^j\), and the off-diagonal ones by \((\sqrt5)^j/2\). Indeed \(|q_+^j|+|q_-^j|\le(\sqrt5)^j(t^j+(1-t)^j)\le(\sqrt5)^j\), and \(2t(1-t)\le1/2\). The maximum row and column sums are at most \(\tfrac32(\sqrt5)^j\). Parseval and density prove the bound, also for compression to the actual integer subset at any fixed \(m\).

Entrywise multiplication of each two-by-two block by \(e^{-(d_i-d_{i'})^2}\) cannot enlarge this norm. In fact the Gaussian is the average of \(e^{iu(d_i-d_{i'})}\) against \(e^{-u^2/4}du/(2\sqrt\pi)\), so on finite vectors this is averaging unitary conjugations of the compressed operator, using the same diagonal phase on both components. The bound extends by density. Multiplying rows by \(\binom3j r_i^j\), summing \(j=1,2,3\) in (AT11) and taking the orthogonal sum of the directions, we conclude that the norm of the departure from identity is at most
\[
              \frac32\big((1+\sqrt5\,r_*)^3-1\big)<0.79.         \tag{AT15}
\]
For instance \(r_*=(2-\sqrt3)/4<0.067,\ \sqrt5<2.237\) suffice. The additional \(o(1)\) of §4.1 is uniform. This estimate retains the whole sixth-order principal polynomial at every direction, including the largest angle. Absolute summation of the same-direction derivative kernels on the full integer line would lose the necessary bound.

## 5. The exact radial correction on the sequence space

On oblique rows define the full normalized function by \(\mathcal V_G/E_0\) on the disk \(|w-n|\le2\). The integral in (AT4) is holomorphic there by the estimates below. On a central row we use its value at \(w=0,\ t=R_i\). The map of interest sends \(y\) to the observations (AT13) of these normalized functions and the single central values.

We claim that the integral part adds \(o(1)\) in norm. In the oblique disks \(\rho=\sqrt w/\gamma_m\), so \(|\rho|\asymp R_i\). For \(0<v\le1\),
\[
     \Re[(Z_v-Z)+(w/v^2-w)]\ge c R_i^2(v^{-2}-1),\qquad
     \Re[H_{\rm an}(Z_v)-H_{\rm an}(Z)]\ge0 .                    \tag{AT16}
\]
The first follows by expanding \(Z_v=(t/v+B)^2\). For the second, if \(v<1\) the argument of
\((v^{-1}-1)[t^2(v^{-1}+1)+2Bt]\) is \(O(1/n)\), as are the arguments on the segment from \(Z\) to \(Z_v\). By (BG13)–(BG14), \(H_{\rm an}'\) on that segment is a positive scalar \(E_{\rm tail}(|Z'|)\) times \(1+O(1/\ell(|Z'|))\), where \(E_{\rm tail}\) is the integral called \(E\) in (BG12). The constants are uniform over the profiles. Thus the derivative in the segment direction has nonnegative real part. The central ray case holds by monotonicity on positive reals.

Using (AT7) and its derivative version, (AT10), (AT16) and the chain rule in (AT3), on the oblique disks we obtain
\[
 \left|\frac{\mathcal B G(t_v,s_v)}{E_0(t,s)}\right|
   \le C\|y\|_2 v^{-11}\log(e+n/v^2)\,
       \exp\left[-cR_i^2(v^{-2}-1)+\frac{2\pi|\Im w|}{v^2}
                                   +\frac{C R_i}{v n^2}\right].  \tag{AT17}
\]
In fact \(|\Im d(Z_v)|\le C(R_i/v)^{1/2}/n\) by the small argument of \(Z_v\). The powers in front come from the \(t^{j-1}\) coefficients and at most six derivatives, each costing at most \(C R_i/v\) by (AT7) and the logarithmic derivatives of \(E\). The two positive terms in the exponent are absorbed after halving the decay coefficient and inserting a bounded factor, since \(|\Im w|\le2\) and \(R_i/n^2=O(1)\). The central ray bound is the same with the logarithmic factor replaced by a constant and the two positive exponent terms absent.

By (D7), \(|L_\rho(v)|\le C\kappa^2R_i^{-2}v^{3/2}\). Integration with \(v^{-3}\) in (AT4) and (AT17) costs at most
\[
           C\kappa^2 R_i^{-4}\log(e+R_i)\|y\|_2
\]
after normalization. Here one uses \(u=v^{-2}-1\) to bound the integral of any fixed power of \(1/v\) times the remaining exponential by \(C R_i^{-2}\), also absorbing \(|\log v|\). This supplies local holomorphic domination and, by Cauchy on the disk of radius one, the same bound on the first derivative for (AT13). The squared bounds are summable with tails tending to zero uniformly because \(R_i\ge\sqrt n\) on joint indices, \(|I_n|\le C\log(e+n)\) and the central radii grow geometrically. Thus the radial part has operator norm \(o(1)\).

Combining (AT15) with the error estimates proves that the entire real map
\[
    \mathcal T:y\ \longmapsto\
       \big\{\,\text{normalized observations of }\mathcal V_G/E_0
                        \text{ on all joint and central rows}\,\big\}
                                                                    \tag{AT18}
\]
is boundedly invertible on the specified \(\ell^2\) space for all sufficiently large starts. For example the norm of its difference from identity is at most \(0.9\) after a fixed increase of the start. At infinite data, the estimates extend by density and (AT7), (AT17) identify the limits with the actual functions and integrals. The inverse is the norm-convergent Neumann series. All bounds are independent of the subsequent physical scales, the selected target, and the profile. In particular the estimate treats the finite earliest angles at their actual size and includes every scaled term of the auxiliary real Helmholtz representation in (D7)–(D9).


## 6. Two Green tests with different tasks

### 6.1. The bound on every finite combination

Use the pole function of (P21) with the exponent in its regularization replaced everywhere by
\[
                   A_* Z+K H_{\rm an}(Z).
\]
The argument in §2 of **sp11-joint** applies. In detail, on (P23) the lower bound \(cK\Phi(R)\) in the real part is needed against at most \(C A_*R\) of loss. Choose \(K\) in §2 of the present chapter large enough to exceed the face coefficient with a fixed margin. For every subsequent fixed \(A_*\), the linear loss is absorbed at large radius by (BG11). The horizontal derivative of the exponent in (P24) has real part at least \(A_*\) for these arguments by (BG15). The branch, compact estimates, normalization and distributional Laplacian are exactly those of (P20)–(P25). Thus the pole test has uniform face cost, including for all \(|X|\le5\) and all profiles.

On the oblique disks of §5 and at central arguments,
\[
       Z_X(t_v,s_v)=\rho^2/v^2+O(R_i/v+1),\qquad
                      \Re(\rho^2)\ge (1-2/n)R_i^2
\]
with the factor \(1\) in place of \(1-2/n\) at the center. In the notation of (P24), \(\Re H_{\rm an}(Z_X)\ge0\) since \(Z_X\) has positive real part for large starts, also on unit tangential disks there. The trace and the harmonic recursion give a bound \(C e^{-A_* R_i^2/(2v^2)}\) for the required fixed derivatives including \(\partial_x D_{\rm ang}\), by absorbing polynomial factors. The reciprocal of \(E_0(t,s)\) is at most \(C\exp(C_3 R_i^2)\) on the undilated disks by (AT10) and (BG14), with \(C_3\) independent of \(A_*\). Fix \(A_*>4(C_3+1)\). The normalized pole reading after the radial integral and the first ray derivative on the smaller disk are \(O(e^{-cR_i^2})\), uniformly. The data in (AT13) and at the central nodes consequently have bounded \(\ell^2\) norm.

Apply (AT18) to their negatives and add \(W_G\) to the pole test. By (AT9) the result has the uniform face bound, it preserves the Laplacian (P20), and at every included node its corrected reading \(q_i\) of (P28) is zero. In this last assertion (AT13) first gives the value at the lower endpoint and the difference quotient, hence it gives both values before undoing division by \(E_0\). The factor \(\rho^3\) is then restored at each node separately. The proof of (D20) from (D23) in **direct-face** applies to the enlarged system. Thus for every finite combination \(Q,Q^\kappa\) of the polynomial, joint and central tests of (D7) we have, with the weight (BG17),
\[
     \sup_{|\xi|\le5}|D_{\rm ang}Q(\xi)|
                              \le C d,\qquad
                       d=\|w_{\rm meas} J Q^\kappa\|_2 .           \tag{AT19}
\]
The smallness bound on \(\kappa\) in the absorption may be fixed before any individual profiles, starts or physical parameters. Concretely (AT9) and the pole bound give a uniform upper bound \(C'\) for the face integral of the corrected pole test, even after the radial correction has been solved. The identity in **direct-face** §2 therefore gives \(4\pi |D_{\rm ang}Q(X)|\le C''(d+\kappa^2 S)\), where \(S\) is the supremum on the left side of (AT19). Absorb \(C''\kappa^2 S\) with this fixed constant. The frequency restriction involves no unknown individual node coefficients. The uniform angular separation from the measured set used in (D7) and (D9) includes the central direction, whose two Kelvin normal coordinates are both \(1/\sqrt2\).

### 6.2. A nonzero central functional with all other readings zero

A second test has **no poles** in the wedge. In (AT18) prescribe zero joint data and the central data
\[
                           \sigma_h=(1+h)^{-1}.
\]
They have bounded \(\ell^2\) norm. The resulting \(W_G\) satisfies (AT9), with zero corrected readings on both actual endpoints in every oblique row, and
\[
            q_{(\mathrm c,h)}(W_G)
                    =\rho_h^3 E_0(\rho_h,0)\,\sigma_h .            \tag{AT20}
\]
For a finite combination in (AT19), denote its central coefficients in (D7) by \(\beta_h\). Green's formula of **direct-face** §2 with this harmonic \(W_G\) gives
\[
         \left|\sum_h\beta_h \rho_h^3 E_0(\rho_h,0)\sigma_h\right|
                              \le C d .                           \tag{AT21}
\]
Indeed the polynomial part of \(D_{\rm ang}Q\) has no sources. The other terms contribute \(4\pi\) times the sum by (P28) and (AT20). The face integral is bounded by \(C d\) by (D23), (AT19) and (AT9). At infinity the test decays faster than every power. As in **direct-face** apply the formula first to the individual dilated static kernels, whose poles lie off both faces. The estimates on the ray and faces justify integrating the resulting identities against \(L_\rho(v)\). There is no Green identity taken across an unresolved ray singularity. In particular (AT21) gives a well-defined functional on the finite **measured vectors** even in the presence of linear dependencies.

## 7. The physical return and saturation on the very same body

To the functional (D24) on this enlarged system add
\[
                \varepsilon_0\sum_h\beta_h
                              \rho_h^3 E_0(\rho_h,0)\sigma_h ,
                   \qquad \varepsilon_0=r^3\delta^2.              \tag{AT22}
\]
Use fixed positive scales \(r,\delta,\ \kappa=\delta r\) as in **direct-return** and **sp11-budget**. The functional in (D24) has its original bound (D26) by (AT19). The added functional has norm at most \(C\varepsilon_0\) by (AT21) and is independent of the analytic input once a profile and scales are fixed. Take the single real Riesz representative on the closed span of all these tests. On polynomial rows and on the oblique rows the new functional is zero apart from (D24). On a central row (D25) cancels the derivative of the analytic field exactly, leaving the prescribed additional value. Thus for \(E_{\rm in}\) denoting the analytic input of **direct-return**, and \(V_{x'}\) the returned potential, the symmetric jet and oblique requirements of (D27) hold, and additionally
\[
 \left.\partial_{Z_x}\big[(E_{\rm in}+V_{x'})(r Z)\big]
                   \right|_{Z=e_t/\rho_h}
                 =\varepsilon_0\rho_h^3 E_0(\rho_h,0)\sigma_h
                                   \qquad(h\ge1).                 \tag{AT23}
\]
Here \(Z\) is the three-dimensional variable in (D25), separate from the scalar square in (AT5). The division by \(E_0\) was used to solve the test interpolation problem only. The recovered physical data in (AT23) are unnormalized.

The order in (AT22) fits the \(O(r^3\delta^2)\) part of (C7), and the norm continuity on the compactifying sequences of **cost9-close** is unchanged by a fixed added functional. As in **sp11-budget** §§5.3–7, the uniform potential estimates, the axis gap, the true graph remainder and the analytic recovery use the same Hilbert input ball and weight. All constants through (AT21) are fixed before the small cubic parameter and finite reference family. Select the scales as there, and increase the global \(N\) if needed to put all the oblique pairs and (AT2) beyond the finite prefix and in the fixed central cone. The dependence of the schedule on the scales is unchanged. The further central points are strictly on the fluid side by the tangent cone. Now fix a profile and apply the same compact physical return of **cost9-close** §7 with (AT22). For the additional central observations the prescribed target is the right side of (AT23). Equivalently the residual is the reading minus this fixed target, and that residual is exactly zero. The low equations and the coupled problem use only the input potential, and no zero value of a central observation enters their proofs. The Riesz bound has only a change of the fixed constant. The incident plane, outgoing equation and all finite controls and independent strict checks remain the same. In particular the proof does not prescribe the pressure of a different field after solving this return.

At the fixed point \(x'=x\) the true physical real component on these points in scaled coordinates is \(\delta^2(E_{\rm in}+V_x)\). Undoing (AT23) gives the exact nonzero physical readings at the center,
\[
       \partial_x\Re U_A(P+\kappa e_t/\rho_h)
             =\frac{\delta}{r}\,\varepsilon_0\rho_h^3
                                       E_0(\rho_h,0)\sigma_h .   \tag{AT24}
\]
For large starts \(E_0(\rho_h,0)\) is positive by (AT10). For each fixed profile,
\(H_{\rm an}(Z)/Z\to0\) on the positive real axis by (BG12) and dominated convergence, since \(W(t)/t\) is integrable on \([C_0,\infty)\). This last limit is needed for one material at a time. No uniform vanishing of \(H_{\rm an}'\) over the profile family was used. By (AT5), (AT10) and (AT24),
\[
       -\log\left|\partial_x\Re U_A(P+\kappa e_t/\rho_h)\right|
                                 =2\pi\rho_h^2+o(\rho_h^2).
\]
The terms \(\log(1+h)\), \(\log\rho_h\) and the linear shift of \(\rho_h\) are all lower order. In the central half-plane of **sp12-center-v2**, take
\(q_h=(\rho_h/\kappa-D_1)^2\) for sufficiently large \(h\). The same physical field has \(p=0\), so the preceding estimate and (AC5) prove
\[
       b_0\le\lim_{h\to\infty}
                \frac{-\log(|h^{[0]}(q_h)|/\|h^{[0]}\|_\infty)}{q_h}
                       =2\pi\kappa^2 .
\]
On the other hand all the oblique pairs of (Z1) vanish at both actual endpoints by the same return. Their weights by (Z2) give
\[
           2^{1/3}\lim_m W_m^\#
                     =2^{1/3}\,2\,(2^{-1/3}\pi\kappa^2)
                     =2\pi\kappa^2
                     \le\inf_k b_k\le b_0 ,
\]
using (AC10). This proves (AT1). Counting any further zeros with multiplicity can only increase the left hand side before taking the limit, and the upper bound for its limsup is unchanged. In fact by (AC9), all additional escaping interior zeros, including nonreal ones, have zero limiting weighted mass, the boundary logarithms converge in the indicated weighted \(L^1\) norm and the individual oblique atoms tend to zero.

Thus the atomic coefficient is attained exactly, while the finite-center boundary cost of (AC20) stays strict. The approach to the center infimum (AC21) occurs along the explicit sequence \(q_h\). The construction also shows why the canonical product weight cannot by itself give a strict contradiction for a nonmatching material at this threshold.
