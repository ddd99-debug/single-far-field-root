# Two reciprocal edge orders and their real high-frequency controls

HM author proof. We compute the exact shape rows of the two corner coefficients at exponents $2/3$ and $10/3$ in the local mixed problem of focus-edge.md. Both use the outgoing inverse of the **whole** apparatus. The second test has a nonintegrable leading power. Its corrections and its Green limit require separate justification. We give the two local pressure models to second relative order with estimates uniform in the local operator comparison, and a real moment construction when the regular coefficients at $2$ and $14/3$ are independent phases.

## 1. Geometry, operators and notation

Use the unit circular rim and the reference parabolic face $x=(\rho^2-1)/2$, $\rho=|u|$, $u=(y,z)$, on a fixed collar in the setting of focus-edge.md §§2–3. The azimuth is $\ell=\arg(z+iy)$. All graph controls and pressure observations below are strictly inside a fixed local coordinate chart. They may approach the rim arbitrarily closely. The graph height is $f=f_*+e$ with $e$ small in $C^{100}$ there and with zero radial jets of orders $0,\ldots,59$ at the rim. Infinite flatness suffices. Use the fixed-domain vertical pullback, equal in a smaller collar to $x=x_0+e(u)$ with the displacement extended by zero for $\rho>1$. In the region used for the profiles, any local change of angle as in (F17) is a **constant** translation. The shifted height is then the one used for $e$. The transition of the local rotation lies outside that region. Require fixed margins for enlarged charts about the active support, including the cutoff used for the singular solutions. Real metrics are used for real parameters. Complex parameters always refer to holomorphic continuations of weak forms on the fixed domain.

The analytic inputs concerning the remote geometry are just the following.

* There is a unique mixed energy solution with outgoing correction for the incident field, and the local energy of its total $U$ is bounded. The incident wave at infinity is held fixed in shape derivatives.
* The mixed outgoing inverse with zero incidence takes compact energy-dual loads in this chart to energy solutions bounded on the chart, with a constant fixed in the comparison. We use these bounds and their small complex continuations as in (F16). All other walls of the mixed problem have their actual homogeneous data. The Helmholtz forms of a coordinate pullback are symmetric in the bilinear convention, including the even-end DtN. No rotational invariance of the remote apparatus is used.

One may thus include the fixed distant balls, connecting walls and local angular changes in those inputs. All estimates are in smaller collars with fixed positive margins from the chart's outer boundary. The homogeneous conditions are Dirichlet on the full graph and Neumann on the plane outside the disk.

Use the conformal coordinates of (H8) in rooms-oblique-high.md at radius one:
$$
 \begin{gathered}
       \rho+i x_0=1+z_*+z_*^2/4,\qquad z_*=t e^{-i\theta},\qquad
       d_*^2=|1+z_*/2|^2,\\
       0<\theta<\alpha=3\pi/4,\qquad
       \lambda_j=(2j+1)2/3,\qquad
       \phi_j=\sqrt{2/\alpha}\cos(\lambda_j\theta).
 \end{gathered}                                                       \tag{W1}
$$
The wall is at $\theta=\alpha$, $t=\sqrt2(1-\rho)$ on it. The plane is at zero. For a pulled-back field use the hat to denote multiplication by $\sqrt\rho$. In the reference geometry the conjugated operator, after multiplication by the conformal factor, is
$$
       \Delta_{\rm tr}+\mathcal V,\qquad
       \mathcal V=B+A\partial_\ell^2,\qquad
       A=d_*^2/\rho^2,\qquad B=k^2d_*^2+A/4.                        \tag{W2}
$$
Here $\Delta_{\rm tr}$ is the flat transverse Laplacian in $z_*$. Both faces retain the flat mixed conditions. The reference multiplier for an outward normal derivative on the graph of a field with zero trace is $A_*(t)t^{-1}\partial_\theta$ on its hatted version, where
$$
    A_*(t)=(d_*\sqrt\rho)^{-1}
           =1+c_* t+\tfrac34 c_*^2 t^2+O(t^3),\qquad c_*=1/\sqrt2.
                                                                    \tag{W3}
$$
On the true graph multiply also by $J_f/J_*$ with $J_f=(1+\nabla f\cdot\nabla f)^{1/2}$ and $J_*=J_{f_*}$, since the normal equals $J_f\partial_x$ on zero trace. The square root continues from its positive branch. This extra multiplier is $1+O(t^{59})$ with the angular orders used here.

Write $A_l,B_l,\mathcal V_l$ for homogeneous Taylor polynomials of degree $l$ in $z_*$ viewed as two real variables. On the unit angular arc denote their values by $A_l^\circ,B_l^\circ,\mathcal V_l^\circ$. A useful special identity is
$$
  A=1-t\cos\theta+\tfrac34 t^2+O(t^3),\qquad
  d_*^2=1+t\cos\theta+t^2/4 .                                     \tag{W4}
$$
It follows by expanding $\rho=1+t\cos\theta+t^2\cos(2\theta)/4$. In particular $\mathcal V_2^\circ$ is independent of $\theta$.

## 2. The four ordinary coefficients

Use the mixed angular conditions in (W1) for every term below. For an energy solution $Y$ of the homogeneous equation in this collar the coefficients $C_j(Y)$ for $0\le j\le3$ are defined by
$$
 \begin{split}
 \widehat Y={}&\sum_{j=0}^3 C_j(\ell)t^{\lambda_j}\phi_j
   +\sum_{b=2}^4 t^{\lambda_0+b}P_b(\ell,\theta)
   +t^4 P_{12}(\ell,\theta)+E,\\
 & t^{-29/6}E\in H^2(d\log t\,d\theta).                            \tag{W5}
 \end{split}
$$
The norm statement holds locally near zero with at least 26 angular $\ell$ derivatives in $L^2(d\ell)$, and the coefficients and indicated traces have at least 24 continuous derivatives in $\ell$ in their respective norms. Norm bounds are by the energy in the larger chart for fixed coefficient bounds. The particular terms are determined by
$$
 \begin{split}
 [\partial_\theta^2+(\lambda_0+2)^2]P_2
              &=-\mathcal V_0(C_0\phi_0),\\
 [\partial_\theta^2+(\lambda_0+3)^2]P_3
              &=-\mathcal V_1^\circ(C_0\phi_0),\\
 [\partial_\theta^2+(\lambda_0+4)^2]P_4
              &=-\mathcal V_2^\circ(C_0\phi_0)-\mathcal V_0 P_2,\\
 [\partial_\theta^2+16]P_{12}
              &=-\mathcal V_0(C_1\phi_1).
 \end{split}                                                        \tag{W6}
$$
In particular $P_2$ is a multiple of $\phi_0$ and $P_{12}=-\mathcal V_0 C_1\,\phi_1/12$. At $\lambda_0+4=\lambda_3$ there is a possible resonance. By (W4) the right side for $P_4$ is a multiple of $\phi_0$. Take $P_4$ in that same line, orthogonal to $\phi_3$. There is no logarithm at this order. Thus $C_3$ refers to the homogeneous $\phi_3$ term alone.

Here are details of the estimates, also for small complex changes of the geometry. Use the ordinary weak equation on the reference chart. Angular difference quotients with localized tests and ellipticity bound the energy of 45 azimuthal derivatives on a smaller collar by the larger energy. Indeed test a differenced equation with the difference times a squared radial cutoff. Its undifferentiated $L^2$ norm costs a previous first derivative and commutators with the smooth coefficients use previous energy derivatives. Absorb a small fraction of the gradient on the left. This proof preserves the traces, also for the natural Neumann side. On each dyadic annulus of radius $r$ cover by balls of radius $c r$ meeting at most one face even on doubling. After scaling, tangential differences and the equation for the normal second derivative give
$$
  r\|D^2 Y\|_{L^2(\mathrm{ball})}
     \le C(\|\nabla Y\|_2+r\|Y\|_2+r\|F\|_2)
$$
for volume load $F$ with right norms on the doubled ball. Use a local mean subtraction for the principal operator on interior or Neumann balls, and Poincaré on the Dirichlet face. The same estimate for angular derivatives follows by induction with coefficient commutators including $rD^2$ of lower derivatives. Summing by bounded overlap and using the angular Dirichlet endpoint to control $Y/t$ in volume gives unweighted strip $H^2$ in $(\log t,\theta)$ for $\widehat Y$ with at least 42 azimuthal derivatives. All these estimates use only the indicated chart coefficients with a uniformly positive real principal form.

The strip Laplacian $\mathcal L=\partial_{\log t}^2+\partial_\theta^2$ applied to a cutoff of $\widehat Y$ thus has right side $-t^2\mathcal V\widehat Y$ near zero plus a term in $t^8 L^2$ in strip measure with 40 azimuthal derivatives. In fact the pullback errors in the physical operator in this region are
$$
    -2\nabla e\cdot\nabla_u\partial_{x_0}
      +(\nabla e\cdot\nabla e)\partial_{x_0}^2
      -(\Delta e)\partial_{x_0}.
$$
Their coefficients have more than the required order of vanishing even after the angular derivatives. The factor $t^2$ absorbs conversion to strip derivatives. The jet assumption and the $C^{100}$ bound suffice by Taylor's theorem, including the tangential derivatives of the zero jets. Terms from the cutoff lie on a compact substrip.

For a strip load in $t^\beta L^2$, $\beta>0$ off the mixed spectrum, the solution after cutoff is a sum of homogeneous powers below $\beta$ and a $t^\beta H^2$ remainder. Indeed invert the entire strip using angular expansion and Fourier transform in $\log t$, with denominators $(\beta+i\xi)^2-\lambda_j^2$ bounded below in modulus by $c_\beta(1+\xi^2+\lambda_j^2)$. The difference is homogeneous mode by mode. Energy at the negative end excludes the negative powers and weighted integrability at the positive end excludes powers greater than $\beta$. Comparison on a fixed finite strip bounds the coefficients. The same calculation applies after subtracting known particular terms with a cutoff.

First shift to $3/2$ to obtain $C_0$. Insert this expansion and subtract $P_2$, then shift to $7/2$ to get $C_1,C_2$. For weight $29/6$ the terms needing further subtraction are precisely $P_3,P_4,P_{12}$, since the next power from $C_1$ is $5$, the first correction of $C_2$ occurs at $16/3$, and $7/2+2>29/6$. Thus (W5) holds. Each shift needs at most two new derivatives in $\ell$ of the preceding field, and the explicit particular terms cost at most four from $C_0$. The quoted derivative counts leave room for one-dimensional Sobolev embedding. The coefficients and remainders depend holomorphically on small complex pulled-back parameters whenever the local energy solution does. Indeed the energy Cauchy formula passes to the stronger local Hilbert estimates on smaller balls by weak compactness, and the strip extractions involve bounded linear inversions and products. Differences of nearby local inputs have the same continuity by these estimates, or by the same proof on their difference equations.

Write $q$ for the true outward normal derivative of the total $U$. On the active wall separate off the terms from $C_0,C_2$ and all of $P_2,P_3,P_4$ with their actual normal factors to obtain $q_{\rm reg}$. With $a_j=\phi'_j(\alpha)$ we have
$$
 \begin{split}
 q_{\rm reg}
     &= A_*(t)\left[c(\ell)t+c^{[3]}(\ell)t^3+b(\ell)t^{11/3}\right]+E_q,\\
 c&=a_1 C_1,\qquad c^{[3]}=-a_1\mathcal V_0 C_1/12,\qquad b=a_3 C_3,\\
 \|E_q\|_{C^{20}_\ell L^2(dt/t,\ t\asymp r)}
     &\le C r^{23/6}.                                              \tag{W7}
 \end{split}
$$
The estimate uses the strip trace of the angular derivative in (W5) and includes the harmless error of dropping $J_f/J_*$. The separated singular terms satisfy a pointwise bound
$$
      |q-q_{\rm reg}|
          \le C t^{-1/3}
                    (\|C_0\|_{C^4}+\|C_2\|_{C^0})
$$
on a smaller collar. Both parts have bounded $L^2(dt\,d\ell)$ with 20 azimuthal derivatives. One may use a fixed wall cutoff on the separated terms, equal to one near the edge and supported where the coordinates hold. Here and below all pressure formulas refer to the local portion of the true wall.

## 3. Canonical reciprocal fields and the Green limit

For $j=0,2$ put $\nu=\lambda_j$, $\psi=\phi_j$ and take signed integer $n$ with carrier $b_n=e^{in\ell}$. The reciprocal field $Z_{\nu,n}$ obeys the homogeneous Helmholtz equation off the edge, homogeneous mixed data, and the true outgoing condition with zero incident field. For $\nu=2/3$ prescribe $\widehat Z=b_nt^{-\nu}\psi$ modulo local energy. For $\nu=10/3$ prescribe, modulo local energy,
$$
  \widehat Z=b_n\left[
     t^{-\nu}\psi+\frac{n^2-B_0}{4(1-\nu)}
                       t^{2-\nu}\psi+t^{3-\nu}\Omega_n(\theta)
                 \right],
 \quad
  -[\partial_\theta^2+(3-\nu)^2]\Omega_n
                         =(B_1^\circ-n^2 A_1^\circ)\psi .          \tag{W8}
$$
Take mixed angular endpoint conditions on $\Omega_n$. Since $|3-\nu|=1/3$ there is no resonance. For fixed $n$, cutting off these terms in a small tube and applying the physical equation **off** the rim gives a residual bounded by $C_n t^{-4/3}$ for the second test. The leading Laplace power vanishes, the constant part $B_0-n^2$ of the potential is canceled by the second term, and its degree-one part by the third. The graph coefficient errors cost only $O_n(t^{60-3-\nu})$. For the first test the residual is $O_n(t^{-2/3})$. These are energy-dual loads since multiplication by $t$ puts them in volume $L^2$ and $\|v/t\|_2\le C\|\nabla v\|_2$ locally on graph-zero tests by angular Poincaré. Thus the cutoff can be corrected by the assumed inverse. The definition does not take a distributional Laplacian through $t^{-10/3}$ at the edge. Uniqueness follows from the energy difference. A homogeneous energy difference off the edge extends through it in the weak formulation by logarithmic cutoffs between $\epsilon^2,\epsilon$ of squared gradient cost $O(1/|\log\epsilon|)$ against bounded tests, followed by value truncation for general tests.

Let $Q_{\nu,n}=\partial_{\rm out}Z_{\nu,n}$ on the open graph, normal out of the mixed fluid. For a smooth height velocity $h$ supported compactly on the active graph strictly off the rim, the Fourier row at index $n$ is
$$
      \boxed{\displaystyle
       (D_f C_j[h])_n=\frac1{2\nu}
                   \int h\,q\,Q_{\nu,-n}\,\frac{du}{2\pi}.}
                                                                    \tag{W9}
$$
The Fourier convention is $\int C_j e^{-in\ell}d\ell/(2\pi)$. In particular the second test gives $C_2$ exactly, without a $C_0$ term.

For real parameters the Eulerian derivative $Y$ of the total is outgoing, with graph trace $-h\,q/J_f$ and all other data homogeneous. Indeed pull back by an extension supported away from the rim and infinity, differentiate the bounded energy inverse, then subtract the transport derivative on that smooth patch. Interior differentiation gives homogeneous Helmholtz and trace differentiation gives the stated data. Near the edge the chart is unchanged by this velocity, so its coefficients in (W5) are exactly the shape derivatives. In the Green identity for $Y\partial_{\rm out}Z-Z\partial_{\rm out}Y$ the free end vanishes by the bilinear outgoing identity, the graph contributes $-\int h q Q\,du$, and all remote boundary terms vanish.

On the inner tube $t=\epsilon$ the reference contribution is exactly
$$
     \int\left[
         \widehat Z\,t\partial_t\widehat Y
              -\widehat Y\,t\partial_t\widehat Z
               \right]\,d\theta\,d\ell .
$$
Indeed the normal is in the direction of decreasing $t$ and the conformal factors cancel in the area times normal derivative. The angular volume factor $\rho$ is removed by the two hats and the weight derivatives cancel. For the true pullback the principal matrix change is $O(t^{59})$. The induced error tends to zero by the power bounds of (W5),(W8), using the annular averages specified next.

Average the tube terms over $\epsilon<t<2\epsilon$ with normalized $dt/t$. The energy correction of $Z$ and its first strip derivatives have bounded $L^2(d\log t\,d\theta\,d\ell)$ there by the endpoint Poincaré inequality, and its scaled azimuthal derivative $t\partial_\ell$ has the same bound. Its products with the decaying primal terms vanish. The remainder of (W5), including first strip derivatives, is $O(\epsilon^{29/6})$ in this norm, enough against $\epsilon^{-10/3}$. These estimates also justify the metric error. For the leading second test, all products of $t^{-10/3}\phi_2$ with $t^{2/3}\phi_0$, $t^2\phi_1$, $t^{8/3}P_2$ vanish by angular orthogonality. The product of $t^{-4/3}\phi_2$ with $t^{2/3}\phi_0$ also vanishes. The term $t^{-1/3}\Omega_n$ tends to zero when paired with any primal term. Hence only $2\nu\int C_j(Y)b_{-n}\,d\ell$ remains for the test of carrier $b_{-n}$. The same conclusion for the first test follows directly from its leading pair. This proves (W9).

The identity extends holomorphically to the fixed-domain parameters. For a real local angle change $\tau$ equal to an angular translation throughout the active and singular chart, a test specified by the same $b_n$ in the changed coordinates is the pulled-back original test multiplied by $e^{-in\tau}$. This follows by the leading terms (W8) and uniqueness. For complex $\tau$ solve directly in the changed coordinates with the prescribed $b_n$. There is no exponential factor in estimating that local test. For the two real components of each output, the holomorphic companion pressure is $\overline{Q_{\nu,-n}(\bar e,\bar\tau,\ldots)}$ at index $n$ with the other parameters also conjugated. It has the **same** carrier and the same real local profiles as $Q_{\nu,n}$. This follows by conjugating power series and the opposite signed carrier. The incoming companion is used only to express the complexifications of real maps.

## 4. High-order profiles with nonintegrable leading singularity

Let $m=|n|>0$, $v=mt$, and use the infinite flat mixed wedge. Define the real profiles
$$
 \begin{split}
  z_0(v,\theta)&=\frac{2^{1-\nu}}{\Gamma(\nu)}
                            K_\nu(v)\psi(\theta),\\
  L z_l&=-\sum_{i=1}^l P_i z_{l-i},\qquad
  L=-\Delta_{\rm wedge}+1,\qquad
               P_i=A_i-B_{i-2},\qquad l\ge1 .
 \end{split}                                                        \tag{W10}
$$
Taylor polynomials are now evaluated at the scaled transverse point $v e^{-i\theta}$, and negative indices stand for zero. The symbol $P_i$ in (W10) is the potential polynomial, distinct from the primal particular terms of (W5). We take all profiles exponentially decreasing at infinity. In the first test, $z_l$ for $l\ge1$ is the energy solution as in (H11). In the second, subtract the following terms with a fixed smooth radial cutoff equal to one near zero before imposing the energy condition:
$$
 \begin{array}{c|c}
      l&\text{term to subtract}\\ \hline
      1& v^{3-\nu}T_1(\theta)\\
      2& -B_0 v^{2-\nu}\psi/[4(1-\nu)]\\
      3& v^{3-\nu}T_3(\theta)\\
      l\ge4&0
 \end{array}
 \quad
 -[\partial_\theta^2+(3-\nu)^2](T_1,T_3)
             =(-A_1^\circ\psi,B_1^\circ\psi).                    \tag{W11}
$$
Use mixed endpoint conditions again.

We justify this recursion. The normalized Bessel factor in (W10) has representation
$$
   \frac{v^{-\nu}}{\Gamma(\nu)}
       \int_0^\infty s^{\nu-1}e^{-s-v^2/(4s)}\,ds .
$$
It is positive. Differentiation yields the modified Bessel equation. Its leading coefficient at zero is one by dominated convergence, and its two convergent Frobenius series have powers $\pm\nu+2j$ with successive ratios $1/[4j(j\pm\nu)]$. Thus for $\nu=10/3$ the two negative powers of $z_0$ are $v^{-\nu}\psi$ and $v^{2-\nu}\psi/[4(1-\nu)]$. The remaining part is $O(v^{2/3})$ with any fixed number of scaled derivatives. At infinity the integral gives exponential decrease including derivatives.

In (W10) one has $P_1=O(v)$, $P_2=-B_0+O(v^2)$, $P_3=-vB_1^\circ+O(v^3)$, $P_i=O(v^{i-2})$ for $i\ge4$ near zero. Therefore at $l=1$ the only load more singular than $v^{-4/3}$ is $-v^{1-\nu} A_1^\circ\psi$. At $l=2$ it is $B_0v^{-\nu}\psi$ and at $l=3$ it is $v^{1-\nu}B_1^\circ\psi$. These are precisely the Laplace contributions of (W11). After subtraction the worst load at each step is $O(v^{-4/3})$ with fixed scaled derivatives, also for every $l\ge4$ by induction. Indeed $P_2$ can multiply the $v^{-4/3}$ term of $z_2$ and $P_4$ can multiply $z_0$, and neither gives a worse power. This load is in the energy dual locally by multiplication by $v$ and angular Poincaré. The coercive inverse of $L$ gives the unique energy remainder. To complete the induction the remainder and its scaled derivatives are $O(v^{3/5})$ near zero: its strip Laplacian has weight $3/5$ since $2-4/3>3/5$ and the energy mass term is multiplied by $v^2$. The strip argument of §2 has no positive indicial root below $3/5$. Embedding and single-face estimates on scaled dyadic annuli give the bound with derivatives. At infinity use the test $e^{2c\min(v,S)}$ times the energy solution outside a fixed inner ball. Completing the square costs $c^2$ of the weighted mass. Taking $c$ small and decreasing it finitely often absorbs all polynomial factors in the recursion. Local estimates on unit balls then give exponential decrease with derivatives. The same proof with just the energy correction at each $l\ge1$ works for $\nu=2/3$.

Use the model with $N=48$,
$$
     S_{\nu,n}=\chi(t)\rho^{-1/2} b_n(\ell)\,m^\nu
                             \sum_{l=0}^N m^{-l}z_l(mt,\theta),      \tag{W12}
$$
with cutoff supported strictly inside the local translation chart. On rescaling, the negative powers in (W10)–(W11) give exactly (W8), since $m^2T_1+T_3=\Omega_n$. The difference from the prescribed cutoff singularity is in energy. Keeping only $z_0$ for the second test would in general violate the energy condition on the correction.

Let $R_{\nu,n}$ be its classical pulled-back Helmholtz residual off the rim. In the physical volume of the reference chart,
$$
        \|\partial_\ell^p R_{\nu,n}\|_2
                  \le C m^{\nu-N+p}\qquad(0\le p\le24).             \tag{W13}
$$
For the reference equation the scaled potential is $A(z_*)-m^{-2}B(z_*)$ with $z_*=(v/m)e^{-i\theta}$. Its expansion through $N$ is $1+\sum_{i=1}^N m^{-i}P_i$, with remainder bounded by $C m^{-N-1}(v^{N+1}+v^{N-1})$. The recursion cancels all products through this order. The omitted products with $i+l>N$, $1\le i\le N$, $0\le l\le N$ are square integrable in scaled area $v\,dv\,d\theta$ even at zero. For $l\le3$ the potentially singular profiles are multiplied by polynomials vanishing to order at least $N-4$, and for $l\ge4$ the profiles are already in energy. The Taylor remainder also has sufficient vanishing. All polynomial losses at infinity are absorbed by exponential decay. Thus the scaled residual is $O(m^{-N-1})$ in this norm. Restoring $m^{\nu+2}$ and the norm volume factor $m^{-1}$ gives (W13) for $p=0$, with cutoff derivatives exponentially small. This argument does not assign a finite local $L^2$ norm to $z_0$ for the second test.

The flat graph error is bounded by a constant times
$$
                     t^{59}|D^2 S_{\nu,n}|+t^{58}|D S_{\nu,n}|.
$$
By (W10)–(W11) a physical derivative of order $h$ costs $m^{\nu+h}$ times $C v^{-\nu-h}$ near zero, with an exponentially decreasing bound for $v\ge1$. Thus the error costs $O(m^{\nu+2-60})$ in volume norm. Up to 24 derivatives in $\ell$ leave the coefficient vanishing estimates intact by the available jets and cost at most $C m^p$ on the model. These arguments prove (W13). In balls at $v$ in a fixed compact positive interval and scaled to unit size by $m$, the residual and its fixed scaled derivatives through order 26 are also $O(m^{\nu+1-N})$ pointwise. This follows from the differentiated Taylor expansions on bounded scaled annuli and the bounds $m^{-h}|D^h e|\le C m^{-60}$ there for $h\le60$.

Let $Y_{\nu,n}=Z_{\nu,n}-S_{\nu,n}$. It is precisely the outgoing energy correction with source the negative residual using the sign of the chosen operator, by uniqueness. The assumed local inverse gives
$$
                    \|Y_{\nu,n}\|_{H^1(\rm local)}
                               \le C m^{\nu-N}.                     \tag{W14}
$$
The coefficient factors passing between volume and variational loads are bounded with the same derivatives. This argument only uses the uniform local mixed inverse. In particular no estimate on the distant far field occurs in (W14).

## 5. Shifted pressure through order two and all angular tails

For either $\nu$ let
$$
  g_l(v)=v^{-1}\partial_\theta z_l(v,\alpha),\qquad
  \begin{cases}
  G_0=g_0,\\
  G_1=g_1+c_*v g_0,\\
  G_2=g_2+c_*v g_1+\tfrac34c_*^2v^2g_0,
  \end{cases}
 \qquad D=v\partial_v,\qquad L_\nu=1+\nu+D .
                                                                    \tag{W15}
$$
All profiles are real. In particular
$$
            g_0(v)=
           -\frac{\nu\sqrt{2/\alpha}\,2^{1-\nu}}{\Gamma(\nu)}
                                      \frac{K_\nu(v)}{v}<0
$$
since $j$ is even in the two tests. Let $M$ be a large positive integer, $|n|=M+j$, $|j|\le M/2$ (here $j$ is a signed **frequency shift**). Put $v=Mt$, $\eta=j/M$. Then on each $I\Subset(0,\infty)$
$$
\begin{split}
   M^{-1-\nu} e^{-in\ell} Q_{\nu,n}(v/M,\ell)
     ={}&G_0+M^{-1}G_1+\eta L_\nu G_0\\
        &+M^{-2}G_2+\eta M^{-1}(L_\nu-1)G_1
              +\tfrac12\eta^2(L_\nu-1)L_\nu G_0+\mathcal E,\\
   \|\mathcal E\|_{C^{20}_{v,\ell}(I\times S^1)}
     \le{}& C_I (1+|j|^3)M^{-3}.                                  \tag{W16}
\end{split}
$$
Here $I$ is compact with positive endpoints and all profiles on the right are evaluated at $v$. The error has a holomorphic continuation and the bounds for Lipschitz differences on smaller parameter balls have an extra factor given by the parameter difference as described below.

Indeed on balls meeting the graph at $mt$ in a fixed compact positive interval and disjoint after doubling from the other face, (W14) gives scaled $H^1$ cost $C m^{1/2}m^{\nu-N}$ by the local $H^1\to L^6$ bound. The rescaled equation has load $O(m^{\nu-1-N})$ with fixed scaled derivatives by (W13) and the subsequent observation. After flattening the graph, iterate the tangential difference estimates and solve for the higher normal derivatives using the equation. The local $H^{23}$ estimate on a smaller scaled ball gives that same scaled energy bound up to a constant, hence a $C^{21}$ bound by embedding. The coefficients are uniformly elliptic in the complex neighborhood in the sense of positive real principal form. The resulting pressure correction divided by $m^{1+\nu}$ is $O(m^{1/2-N})$ in scaled derivatives through order 20. Returning to ordinary azimuthal derivatives and removing the carrier costs at most $C m^{20}$. Dropping the factor $J_f/J_*$ in the model costs only $O(m^{-59})$ in the scaled formula before angular differentiation. Thus (W3),(W12) give, after demodulation and division by $M^{1+\nu}$,
$$
  \sum_{l=0}^2 M^{-l}(1+\eta)^{1+\nu-l}
                  G_l((1+\eta)v)+O_{C^{20}}(M^{-3}).
$$
Taylor in $\eta$ gives exactly (W16). In particular both orders of the test frequency shift must be kept when a larger column multiplies this kernel.

For any fixed $a_0>0$, $M\ge1$ and **all** signed $n$, on the active chart $0<t<t_*$,
$$
 \big\| e^{-in\ell}Q_{\nu,n}
       \big\|_{H^{20}_\ell L^2(a_0/M<t<t_*)}
            \le C_{a_0}(1+M^{\nu+1/2}).                            \tag{W17}
$$
There is no dependence on the carrier order in this bound. Indeed for $n\ne0$ the entire demodulated model pressure is bounded by $Ct^{-1-\nu}$ using the profile estimates at zero and exponential decay at infinity. The same bound holds after 20 azimuthal derivatives since only smooth graph factors remain. Integration gives its contribution to (W17). The estimate for the correction uses local derivatives as follows.

By localized difference quotients in $\ell$ as in §2, (W13)–(W14) give $\|\partial_\ell^pY_{\nu,n}\|_{H^1}\le C m^{\nu-N+p}$ for $p\le20$ on a smaller chart still containing the active region. At each step the differentiated load is controlled by (W13), and the coefficient commutators by earlier energy estimates. On an annulus $t\asymp r$, scaled $H^2$ estimates and the trace estimate on the graph for first derivatives give
$$
      \|\partial_\ell^p\partial_{\rm out}Y_{\nu,n}\|_{L^2(\text{wall annulus})}
                \le C r^{-1/2}m^{\nu-N+p}.
$$
For detail, on balls of radius $c r$ centered on the face the scaled $H^2$ cost after returning to a first-derivative trace is bounded by $C r^{-1/2}$ times the sum of the first derivative norm, $r^{-1}$ times the volume norm and $r$ times the load norm on doubled balls. The middle term is controlled by Dirichlet Poincaré. Terms from differentiating the operator through order $p$ involve at most $rD^2$ of earlier angular derivatives in the same estimate, bounded by induction on nested annuli. The surface norm is comparable to $L^2(dt\,d\ell)$. Bounded overlap proves the displayed bound. Demodulation gives the same order by the product rule. Sum squares over the dyadic annuli $r\gtrsim a_0/M$. Their $r^{-1}$ sum is $O_{a_0}(1+M)$. This proves (W17) since $\nu-N+20<0$. For order zero use the fixed cutoff singularity of §3 and its weighted estimate $tR_{\nu,0}\in L^2$ with angular derivatives instead of (W13). The difference quotient energy estimate still uses a bounded dual load by angular Poincaré. On each annulus $r\|R_{\nu,0}\|_2$ is bounded as required. This proves (W17) for zero order too.

All these local estimates apply to the small complex parameter continuation. The singular cutoff and scalar profiles do not depend on the perturbation. Residuals are holomorphic in their stated load spaces by the local coefficient formulas and weighted bounds. The regular corrections depend holomorphically on the parameters in energy by the assumed inverse. Passing the Cauchy integrals to the stronger local Hilbert norms by the uniform estimates above proves holomorphy there as well, followed by embedding for (W16). On smaller parameter balls Cauchy estimates give the same orders for fixed derivatives, including Lipschitz differences in the corresponding parameter norms. The estimates also hold for the conjugate partners. For any finitely many bounded test orders, on compact active subannuli continuity under operator-norm comparison of the two local inverses follows by using the fixed cutoff of §3 and then the local smooth-face estimates. This proof of (W16)–(W17) uses neither a global rotation of the outer walls nor a bound on the global inverse of all the apparatuses.

## 6. Real moment choices for the two rows

We record one direct use of (W16). For the two scaled rows multiply the output $C_j$ in Fourier order $n$ by $\max(1,|n|)^{-(\nu-2/3)}$. The factor is one for the first row. For the regular pressure in (W7) the columns below give independent leading responses in the two phases $C_1(\ell),C_3(\ell)$ when these span the complex plane over the reals. This is a local linear calculation. It does not give the required finite low-order ranks by itself.

For $v\in(1,2)$ write
$$
   F_\nu(v)=v g_0(v),\qquad
   Y_\nu=(\nu+D)F_\nu,\qquad
   T_\nu=v^2F_\nu,\qquad B_\nu=v^{8/3}F_\nu .
$$
For a smooth real profile $a$ supported compactly there and a weight $W$ denote $\int aW\,dv$ by $W[a]$. In each regular shape row use (W9), giving the fixed factor $1/(2\sqrt2\nu)$ by $du=(1-c_*t)dt\,d\ell/\sqrt2$. For an input character at order $m$ put $M=|m|$ and $j=|n|-M$, $|n-m|\le M/2$. After removing the two character factors, the rough scale in the $c$ part of the radial integral is
$$
       M^{-1/3}(M/|n|)^{\nu-2/3}.
$$
Relative to this scale the weight against the profile for $c$ is
$$
     F_\nu+M^{-1}(L_{1,\nu}+jY_\nu)
       +M^{-2}(L_{2,\nu}+jL_{11,\nu}+j^2 L_{02,\nu})
                             +O_{C^{12}_\ell}((1+|j|^3)M^{-3}).
                                                                    \tag{W18}
$$
Here define $L_{1,\nu},L_{2,\nu},L_{11,\nu},L_{02,\nu}$ by multiplying the explicit right side of (W16) by $v A_*(v/M)(1-c_* v/M)$ and collecting the displayed powers. In particular
$$
      2L_{02,\nu}=(\nu-1+D)(\nu+D)F_\nu=(2\nu-1)Y_\nu+T_\nu ,
$$
by $D^2F_\nu=(v^2+\nu^2)F_\nu$. The $c^{[3]}$ and $b$ terms of (W7) have respective leading weights $M^{-2}T_\nu$ and $M^{-8/3}B_\nu$. Their next terms cost a further factor $O((1+|j|)/M)$ on this range. The error $E_q$ costs $O(M^{-17/6})$ relative to the $c$ scale in the integrated expression, by Cauchy–Schwarz on $1<v<2$.

The four weights $F_\nu,Y_\nu$ for the two $\nu$ are independent. Indeed their leading powers at zero are $-2/3,2/3,-10/3,-4/3$, respectively, with nonzero coefficients. One can see this by $D K_\nu+\nu K_\nu=-v K_{\nu-1}$ and $K_{-\beta}=K_\beta$, both immediate from the integral in §4 by differentiation and substitution. A relation on $(1,2)$ extends to all positive $v$ by analyticity.

The two weights $B_\nu$ are independent modulo the span of all $F_\nu,Y_\nu,T_\nu$. To see this use
$$
   K_\nu(v)=\sqrt{\pi/(2v)}e^{-v}
                    \left[1+(4\nu^2-1)/(8v)+O(v^{-2})\right].
$$
For example the integral in §4 after substitution $s=v e^w/2$ gives the usual integral $\int_0^\infty e^{-v\cosh w}\cosh(\nu w)\,dw$. Put $y=2\sinh(w/2)$, so the density multiplying $e^{-v(1+y^2/2)}$ is $1+(\nu^2/2-1/8)y^2+O(y^4)$ near zero and grows at most polynomially away from zero. The Gaussian integrals give the stated expansion. Divide by the common exponential and square-root factor. The leading power $8/3$ from the two $B_\nu$ must cancel. The integer power $2$ from the ordinary terms must then cancel, leaving the power $5/3$ only from the two $B_\nu$. The two coefficients there, relative to their respective leading ones, are distinct. This proves the assertion. No independence of all six ordinary weights is required.

For the two columns in the $c$ phase take $M^{1/3}a(Mt)$ and prescribe the two $F_\nu[a]$ arbitrarily. For each of the two columns in the $b$ phase take
$$
               M^3\left[a(Mt)+M^{-1}a_1(Mt)+M^{-2}a_2(Mt)\right].
$$
Choose profiles in this order, simultaneously for the two rows:
$$
 \begin{split}
    F_\nu[a]=Y_\nu[a]=T_\nu[a]&=0,\qquad
                                    B_\nu[a]\ \text{prescribed},\\
    F_\nu[a_1]&=-L_{1,\nu}[a],\qquad
                       Y_\nu[a_1]=-L_{11,\nu}[a],\\
    F_\nu[a_2]&=-L_{2,\nu}[a]-L_{1,\nu}[a_1].
 \end{split}                                                       \tag{W19}
$$
These choices exist by the independence just proved, for instance by a Gram matrix of a basis with a smooth nonnegative bump positive on an open subinterval. They remove every term of (W18) through relative order two, including all $j$ terms, and the $c^{[3]}$ term as well. Prescribe the two target moments in each phase to get a coordinate vector, allowing for the constants $a_1,a_3$ from the ray derivatives in (W7) and the factor $1/(2\sqrt2\nu)$ from (W9). The profile subscripts in (W19) are independent of those constants. Thus the leading responses are exactly $C_1$ or $C_3$ in the desired row. The unabsorbed output factor $(M/|n|)^{\nu-2/3}=1+O(|j|/M)$ changes only the error. After radial integration the error is bounded in $C^{12}_\ell$ by $C M^{-1/6}(1+|j|^3)$, since $8/3-17/6=-1/6$ and $8/3-3=-1/3$. Integration against the leftover character gives summable Fourier tails. Outside this frequency range (W17) and 20 angular derivatives of the regular pressure give a bound $C(1+M)^7(1+|n-m|)^{-20}$ by angular integration by parts. These estimates are for the regular rows. At a nonzero residual the omitted singular coefficients in (W7) must still be controlled, for example by the smallness of the current defect on analytic strips.

This proves the two test and moment assertions. It does not impose an additional incoming field, or turn elimination of two mixed corner coefficients into a true full-wall mirror identity.
