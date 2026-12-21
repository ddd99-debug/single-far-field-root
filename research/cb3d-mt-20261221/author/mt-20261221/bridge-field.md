# The weighted physical trial equation

## 1. Definition and multiplication

Use a rectangular chart $\mathcal D_*$ in $(u,A_0)$ containing all shifted supports, with $A_0\ge0$ and extra clearance from the other three faces. Use a larger such chart for the unshifted solves. The bottom is analytic and rotational on both charts. These sizes are fixed before taking $\tau$ small. In particular all faces except the true bottom are at distance much greater than $b\tau$ from the seam. For the $W$ field use physical units in the definition, equivalently conjugated units by multiplication by the smooth axisymmetric $\sqrt\rho$. Put $K=k+1$, $\delta_n=N_n^{-1}$ and $D_n=d_*+\delta_n$. For a mode function $f$ of the two real variables set
$$
 |f|_{n,Y}=\sum_{j=0}^K\delta_n^j
        \|\partial^j f\|_{\infty,B(Y,c\delta_n)}
    +\delta_n^{K+1/2}[\partial^K f]_{1/2,B(Y,c\delta_n)},\qquad
 \|f\|_{\mathcal L}
  =\sum_n N_n^{q-1}\sup_{Y\in\mathcal D_*}
         e^{s(Y)|n|}D_n(Y)^{-K}|f_n|_{n,Y}.                       \tag{BR10}
$$
Here $B$ is intersected with the rectangle and $c>0$ is fixed and small. Fixed changes in $c$ are harmless by a finite covering and the Lipschitz and comparability properties of $s,D_n$. Write $\mathcal Y$ for the space with norm given by (BR10) on the tuple
$$
            (N_n V_n,\partial_u V_n,\partial_{A_0} V_n).
$$
Require zero bottom trace. Also require the transverse jets through degree $K$ to satisfy the homogeneous unperturbed equation through degree $K-2$ on the seam. This last condition, mode by mode, involves no interior equation off the seam. Denote by $\mathcal Y_0$ its closed subspace of zero jets through $K$. These are real Banach spaces with conjugate-paired Fourier coefficients, by completeness of each Hölder space and absolute summation. Their norms include the ordinary $H^1$ norm needed for all local form calculations. The trial variable $V$ for $W$ is in $\mathcal Y_0$, with center $W_0$.

The fluxes and lower terms of the form source $K_h V$ in the $W$ equation of (RG22), using $V$ in place of the returned field, belong to $\mathcal L$ with smooth dependence and bound
$$
     C\big(\|h_{\rm in}\|_{\mathcal D}
                    +\|h_{\rm out}\|_{C^{q+m+12,1/2}}\big)
                                      \|V\|_{\mathcal Y}.         \tag{BR11}
$$
We give details since ordinary finite-order inverses in a geometric norm alone do not imply this. The pulled-back difference coefficients are analytic functions of the shift and its first derivatives with smooth axisymmetric factors. The coefficients vanish at zero shift. This follows from the analytic dependence of the cylindrical metric, density and transformation matrices in $a$ and the gradient, with the fixed cutoffs evaluated before the shift. Each shift derivative has summable bounds with weight $e^{s|n|}N_n^{q-1}$ and local scaled derivatives through $K+1$. This follows from (BR8), $s(u,A_0)\le s(u,0)$, and ordinary Fourier integration by parts for the complementary cutoff piece. Each fixed coefficient of the Taylor series in these variables has scaled norms bounded exponentially in the degree, by Cauchy estimates on the metric and the fixed number of derivatives. These estimates apply to fluxes, where one derivative of $V$ may be angular, and to undifferentiated terms.

For a component $g$ of the field tuple, define $g_n^\#$ by removing $N_n^{q-1}$ from that term in (BR10). At $d_*\le\delta_n$ direct integration along the segment from the seam gives, for $0\le j\le K$,
$$
  e^{s|n|}|\partial^j g_n|\le C g_n^\# d_*^{K-j}.                 \tag{BR12}
$$
Indeed the jets below $K$ vanish, the weight increases toward zero, and the $K$th derivatives there are bounded by (BR10). The same estimates with the usual scaled powers hold on radius-scale balls of a fixed comparable size. Consider a product of any number of shift factors and this component, at a tuple of frequencies whose largest $N$ is $N_*$. First take scaled derivatives at radius $1/N_*$. Then the field factor has bound
$$
             C g_n^\# e^{-s|n|}(d_*+1/N_*)^K.
$$
For $d_*+\delta_*\ge\delta_n/4$, $\delta_*=1/N_*$, use the original scaled bound, and otherwise use (BR12), together with the Hölder estimate for the highest derivatives in the definition. The other factors have the same individual bounds as before without this power. On a ball of size $c/N_{\rm out}$ each point therefore has the desired weight and the required power $D_{\rm out}^K$ up to a factor $C(j+c)^K$ for $j$ input factors. Indeed $\sum|n_i|\ge |n_{\rm out}|$ at that point and $\delta_*\le j\delta_{\rm out}$. This extra polynomial in $j$ can be absorbed in the exponential bounds in $j$. To pass to the larger scaled derivative norm costs at most $C(1+N_*/N_{\rm out})^{K+1}$, by the smaller-ball estimates for nearby differences and the sup bounds for larger differences. Since $N_{\rm out}$ is at most the number of factors times $N_*$, this cost multiplied by $N_{\rm out}^{q-1}$ is bounded by $N_*^{q-1}$ times at most an exponential in the number of factors. The individual frequency sequences are summable with that highest weight. The product rule costs at most another exponential. This proves (BR11) by convolution and the convergent power series, including Fréchet derivatives. The coefficients vanish to sufficiently high order at the seam by the fixed low real jets, so the difference source has zero jets through degree $K-2$ there also off a solution.

## 2. Actual inverse and the angular speed

For sources in (BR11) the unshifted coupled inverse, restricted to the $W$ working chart, maps the form data into $\mathcal Y$ boundedly. Any homogeneous background on a larger chart with zero trace there maps compactly from its local $H^1$ norm to $\mathcal Y$, as long as it is a solution there. Here the word homogeneous refers only to the $W$ equation on the chart. All other regions of the actual geometry and the other component of the coupled equation enter via local $H^1$ bounds on the larger chart.

Here is the modewise estimate. The unshifted chart is rotational. In the physical transverse coordinates $(u,a)$ conjugate as in (RG1). The large-mode equation has positive potential at least $.99^2 Q_n^2$ in the minus sign convention. The chart can be chosen small enough to give this margin and to distort lengths by a factor at most $1.005$ in passing to $(u,A_0)$. Extend the form source by zero beyond its support in the larger chart, with the same local norms up to a constant. Solve the local zero Dirichlet problem on an intermediate rectangle in that chart (in physical coordinates a curvilinear rectangle), with a fixed clearance from the working chart except at the true bottom. The lower terms introduced by conjugation and coordinate changes are smooth bounded multiples of fluxes or the given scalar form terms, and angular divergence costs at most $|n|$. For large modes the zero Dirichlet inverse exists by coercivity.

For clarity, center at a point $Y$ of the working chart and use the multiplier
$$
              \varphi(X)=\exp[-.955 Q_n |X-Y|],
$$
where distance is physical transverse distance. Test the negative-Laplacian equation for a mode $v$ with $\varphi^2\bar v$ and take real parts. The gradient term is $\|\nabla(\varphi v)\|_2^2-\|v\nabla\varphi\|_2^2$. Since $.955<.99$, absorption and Cauchy give
$$
 \|\varphi\nabla v\|_2+N_n\|\varphi v\|_2
             \le C\|\varphi\,(\text{form coefficients})_n\|_2.
                                                                    \tag{BR13}
$$
On the right the coefficients mean the given fluxes and scalar terms prior to divergence. In particular a factor $|n|$ from the angular divergence is already paid by the mass norm on the left. The weighted square-integral on the right, after taking a square root, is bounded by
$$
        C \delta_n e^{-s(Y)|n|} D_n(Y)^K f_n^\# ,
$$
using the summands of (BR10) for the data. Indeed the exponential loss from $s$ is at most $.92\cdot1.005\, Q_n|X-Y|$, the ratio of powers is bounded by $C(1+N_n|X-Y|)^K$, and the integration is two-dimensional. Scale to a ball of radius comparable to $\delta_n$ about $Y$. The resulting local $L^2$ bound for $N_n v$ and the scaled $C^{K,1/2}$ bound on the fluxes yield the scaled $C^{K,1/2}$ bound on $(N_n v,\nabla v)$ there by ordinary interior or smooth Dirichlet estimates. In scaled coordinates the coefficients and the potential divided by $N_n^2$ have uniformly bounded fixed derivatives. The bottom estimates apply with zero trace. This proves (BR10) for this local particular solution.

The difference from the actual inverse is homogeneous on the intermediate chart with zero bottom data. Its local $H^1$ norm is controlled by the unshifted physical inverse bound and (BR13) with the unweighted multiplier one. Its restriction gains an exponential $e^{-c|n|}$ with a fixed $c>\tau$ by comparison from the other faces, since those faces can be held at fixed distance when $\tau$ is taken small. More explicitly, shrink the intermediate chart slightly first, bound the mode on its artificial faces by a polynomial in $N_n$ times the local norm by homogeneous interior and bottom estimates, and compare with the sum of exponential barriers from the two vertical sides and top. The vertical sides are at fixed $u$, and the top can be taken at fixed $a$ with the same clearance. The physical transverse Laplacian and positive potential give these barriers as in (BR5). Fixed derivatives on a smaller chart cost only polynomial factors. This proves the compact assertion for the homogeneous part by summing the tails and using the next derivatives on the finite modes. The bounded modes omitted from the local particular argument obey the required ordinary elliptic estimates directly, using the actual larger-chart norm. The argument also applies to differences between two unshifted solution operators with identical local form data. In that case there is only a homogeneous part. It is thus sufficient to know convergence with first parameter derivatives in the supported-data to local $H^1$ norm in the finite illumination step. This verifies the gain for the actual coupled operator, without any uniform inverse bound outside the working regions.

## 3. The jet quotient

Use $\partial_{A_0}$ for the transverse derivative on the bottom. On $\mathcal Y$ the map
$$
     \mathcal D_j V=\partial_u^j\partial_{A_0}V|_{u=A_0=0},
       \quad 0\le j\le k,\qquad
     \sum_n e^{\tau|n|}N_n^{q+k-j}|(\mathcal D_j V)_n|<\infty     \tag{BR14}
$$
is bounded into the displayed spaces by (BR10) at the seam. Its kernel is $\mathcal Y_0$ by the homogeneous jet recursion. It has a bounded right inverse. For each mode take the Taylor polynomial through $K$ determined by zero bottom values, the indicated mixed derivatives and the equation. Multiply it by a cutoff equal to one near zero supported in $d_*\le c\delta_n$. In variables scaled by $\delta_n$, prescribing the $j$th derivative costs a field factor $\delta_n^{j+1}$, and the remaining jet coefficients in scaled variables have bounded recursion constants since the scaled potential is bounded in fixed smooth orders. This gives exactly the norm in (BR14). The same assertion holds in conjugated coordinates or using unit pressure, as the change of finite rows is triangular with nonzero diagonal and lower rows have successively stronger weights. This establishes an actual Banach quotient for the residual, not a prescription of Cauchy data for the unknown physical solution.
