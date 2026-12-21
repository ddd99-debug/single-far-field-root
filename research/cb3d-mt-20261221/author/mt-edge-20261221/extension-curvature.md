# A nonumbilic curvature term is unbounded in the planar Kelvin calibration

MT author stress test. The wall in this example is a genuine legal finite obstacle. The incoming field is one coefficient-one physical plane and the shape derivatives below are derivatives of its actual outgoing exterior solution. The result concerns **keeping the planar moment coordinates** while giving the wall a quadratic jet. It does not rule out new coordinates adapted to that jet, a joint cancellation after changing the tests, or a physical match.

We use the weight $W$, norm $\mathcal H$, and singular test normalization (K1)–(K6) of the MT Kelvin manuscript, with any one fixed $\lambda>1$, and $K=1$. Thus $R=|\xi|$, $\Psi(R)=\int_0^{\sqrt{1+R^2}}\log^{-\lambda}(e+t)\,dt$ and
$$
                  W^2=\xi_1^4 R^{B-3} e^{-2\Psi(R)} .
$$
In particular $\Psi(R)\sim R/\log^\lambda R$ as $R\to\infty$ by l'Hôpital. We write $A_j=(3/2)_j/j!$ and use complex tangential coordinates $w=Y_1+iY_2$, $z=Z_1+iZ_2$, $\zeta=\xi_1+i\xi_2$. Taylor coefficients use the independent monomials $w^j\bar w^k$. The bounds $c\sqrt{j+1}\le A_j\le C\sqrt{j+1}$ follow by summing $\log(1+1/(2l))$.

## 1. The physical mixed derivative and the statement

Take a smooth sound-soft obstacle with a planar open patch. For example smooth a ball by replacing a small disk in the graph at its top by the tangent plane using a cutoff, agreeing with the ball outside twice that disk. The modification is small in $C^1$ for a small disk, so the result is smoothly embedded with connected material, whole wall and exterior. Take the actual plane $e^{iz_{\rm phys}}$. There is a point $P$ on the planar patch and a fixed phase $\eta$ such that in orthonormal coordinates $(a,Y)$ centered there, $a>0$ the fluid side, one has
$$
     q=\partial_a U_A(0,\cdot),\qquad
              \Re(\eta q(Z))=b Z_1+O(|Z|^2),\qquad b>0.          \tag{F1}
$$
Indeed $q$ is not identically zero on any open patch by uniqueness of the Cauchy problem. On a disk where it is nonzero its phase cannot be constant, since that would make a fixed real projection of the total have zero Cauchy data. Interior continuation and the prescribed sinusoid plus decaying scattered wave preclude this. Choose a point of nonzero phase gradient, the phase rotation and then the tangential axes. No phase depends on the polynomial or deformation parameter.

Use vertical graph parameters $\epsilon h+t f$ compactly supported in the planar patch. Near $P$ take $h=(Y_1^2-Y_2^2)/2$ and continue with a cutoff inside the patch. For fixed sufficiently small $r>0$, let
$$
       \xi=rZ/|Z|^2,\qquad
       f=f_v(Z)=\chi(|Z|)\,\xi_1^3 R^B e^{-2\Psi(R)} v(\xi),      \tag{F2}
$$
with $\chi$ a smooth nonnegative cutoff equal to one near zero and supported on a sufficiently small disk to be fixed below. For every polynomial $v$ the height is smooth and flat at $P$. For each test pair take parameters in a sufficiently small neighborhood of zero. All materials are then legal. Multiplication of (F2) by a fixed power of $r$ only multiplies the mixed derivative by that fixed factor.

Let $q_{\epsilon,t}$ be the true normal pressure on the moved wall in these graph coordinates. For a real polynomial
$p=\sum p_{jk}\zeta^j\bar\zeta^k$, define the planar pressure functional
$$
  L_{p,r}(g)=2\pi\sum_{j,k\ge0}
          \frac{r^{j+k+1}p_{jk}}{A_j A_k}\,D_{kj}(g),                \tag{F3}
$$
where $D_{kj}$ are the angular harmonic coefficients of §2. We prove
$$
 \sup_{p,v}
  \left| L_{p,r}\left(\left.\partial_\epsilon\partial_t
                       \Re(\eta q_{\epsilon,t})\right|_{(0,0)}\right)\right|
            =\infty .                                             \tag{F4}
$$
The supremum is over real polynomials of $\mathcal H$ norm at most one, even separately in $\xi_1,\xi_2$, orthogonal in $\mathcal H$ to the three low polynomials $1,\xi_1,\xi_2$. These polynomials lie in the forbidden test space of (K7) after low subtraction: a harmonic polynomial odd in $a$ and invariant under $a\leftrightarrow Y_1$ must be odd in $Y_1$, whereas a normal derivative even in $Y_1$ yields an even-in-$Y_1$ harmonic polynomial. Orthogonality follows by reflection. The parameter $v$ thus also belongs to the high polynomial space of that construction. We measure the uncorrected mixed derivative. No assertion about a further finite- or infinite-dimensional feedback operator is built into (F4).

## 2. The spherical normalization

Define the triangular coefficients $D_{jk}$ by the formal identity
$$
  g(w)=\sum_{j,k} D_{jk}(g) w^j\bar w^k
   \sum_{l\ge0}\frac{(-1)^l(w\bar w)^l}
     {2^l l!\prod_{s=1}^l(2(j+k+1)+2s+1)} .
$$
Indeed the second sum is the radial factor for the regular three-dimensional Helmholtz solution with leading harmonic degree $j+k+1$, evaluated on the plane after taking its normal derivative. This follows by substitution into the radial ODE. Consequently $D_{jk}$ gives the leading normal coefficient in the harmonic component, rather than the entire Taylor coefficient which also contains lower radial corrections.

For fields with formally vanishing planar trace, (F3) is the half-spherical flux normalization of (K2)–(K7). To verify the constant it suffices to do so at zero wave number, because at each degree the Wronskian factor $2n+1$ and the leading harmonic pairing are identical. At zero wave number use the half-space Poisson solution with boundary datum compactly supported off zero. Its normal derivative near zero is the integral against $(2\pi)^{-1}|Z-Y|^{-3}$, by the reflected fundamental solution. The coefficient of $w^k\bar w^j$ in that kernel is
$$
           \frac{A_k A_j}{2\pi}|Z|^{-3} z^{-k}\bar z^{-j}.
$$
The singular harmonic flux on such a field equals the integral of its boundary datum times $r|Z|^{-3}p(\xi)$ by Green's formula, which is exactly (F3) with the ordinary Taylor coefficients. Equality on all these data identifies the two linear functionals on finite coefficient lists: the indicated Laurent monomials are independent on an open set by radial and angular powers. At wave number one the radial triangular transformation therefore yields (F3).

If $g_{jk}$ are the ordinary Taylor coefficients, then
$$
   D_{jk}(g)=\sum_{a=0}^{\min(j,k)} d_a(n)\,g_{j-a,k-a},
   \qquad n=j+k,\qquad d_0(n)=1,\quad
       |d_a(n)|\le (C/(n+1))^a.                                \tag{F5}
$$
To see this, invert the lower triangular system by substitution. In a term indexed by a composition $a=b_1+\cdots+b_l$, set $B_i=\sum_{j\le i}b_j$. The denominator includes, up to numerical factors, the integers $n-2B_i+s,\ 1\le s\le b_i$. They occupy disjoint blocks of $a$ distinct positive integers in $[n-2a+1,n]$.
 For $a\le n/4$ their product is at least $(n/2)^a$, and for $a>n/4$ it is at least $a!\ge(n/(4e))^a$. The number of compositions is at most $2^a$. This proves (F5). In particular (F3) applied to a family of functions uniformly holomorphic and bounded on a fixed disk remains bounded at unit polynomial norm. Use Cauchy bounds, (F5), and the fact that the coefficients of unit polynomials are at most $C_A A^{-n}$ for each fixed $A>1$, by (K1) in complex coordinates.

## 3. The true singular kernel for this variation

Write $\Lambda$ for the outgoing Dirichlet-to-normal map on the old material. Differentiating the constant zero boundary condition twice gives outgoing variations with data $-h q,-f q$ and then
$$
        h\,\Lambda(fq)+f\,\Lambda(hq)-hf\,\partial_a^2 U_A .
$$
On the plane $\partial_a^2 U_A=0$ by the equation. When differentiating the pressure itself the additional pulled-back terms at $P$ contain $f$ or its derivatives, or tangential derivatives and $\partial_a^2$ of the first variation with data $-f q$ restricted to the plane. Those terms are flat, by the equation and (F2); at first order the graph normal changes by a tangential vector. Thus the full Taylor series of the mixed pressure is that of
$$
          \Lambda h\Lambda(f q)+\Lambda(f\,\Lambda(hq)).           \tag{F6}
$$
Smooth dependence follows from the ordinary pulled-back exterior inverse and local boundary estimates, as detailed in edge-exact.md §1. For each polynomial all derivatives are taken at a genuine fixed material.

We next compute the first kernel in (F6) between points near $P$ and off the diagonal, modulo a kernel holomorphic on a fixed complex bidisk. Let $\Lambda_0$ be the upper half-space outgoing map and take $h_2=(Y_1^2-Y_2^2)/2$. Then the singular kernel there is that of $\Lambda_0 h_2\Lambda_0$. Here is the locality justification.

* In a smaller chart the kernel of $\Lambda-\Lambda_0$ is jointly analytic. The difference of the physical Green function and the reflected half-space kernel has no interior pole in that region and has zero planar trace in both variables. One may cut off the reflected kernel near the chart, leaving a volume load in a separated shell. Its values and derivatives there are analytic in the other variable on the smaller chart. Applying the exterior inverse and interior odd reflection on the zero trace part proves the assertion for its two normal derivatives as well.
* Take the cutoff of $h$ inside such a chart. Terms with one analytic kernel remain jointly analytic near $P$ after composition. For instance $\Lambda_0$ applied to compactly supported data analytic near the observed disk returns an analytic function there, also with a holomorphic parameter. For this, solve the analytic Cauchy problem locally with those value data and zero normal derivative (the constant-coefficient series converges by the factorial estimates of edge-exact.md §2), subtract from the true solution, and use odd reflection with interior estimates. The input away from this disk needs only fixed finite norm bounds. Reciprocity allows the same argument in either variable.
* To replace the cutoff quadratic by $h_2$ in the half-space product, first take wave number $\kappa=1+i\delta$ with $\delta>0$ and then let $\delta$ decrease to zero. The removed integral is over tangential points separated from both observed variables. Over a bounded set it is analytic. At large radius $t$, the two half-space off-diagonal kernels are $e^{i\kappa d}(1-i\kappa d)/(2\pi d^3)$ with $d=t+O(1)$ for both arguments. Including the quadratic and polar measure, the resulting integrand is $e^{2i\kappa t}$ times an analytic amplitude $O(1/t)$ with radial derivative $O(1/t^2)$, uniformly on small complex observed disks and $0\le\delta\le1$. This follows by expanding $d/t$ in $1/t$. Integration by parts gives a uniformly convergent analytic limit. The compactly cut product converges locally to the real-frequency one, for instance by the reflected fundamental solution and smooth convergence of the difference of wave-number kernels away from their common leading diagonal term. The extra diagonal singularities in the difference are at worst locally integrable $O(1/d)$, also after moving tangential derivatives onto the smooth input.

For $\delta>0$ the multiplier of $\Lambda_0$ is $-d$, $d=\sqrt{|\omega|^2-\kappa^2}$, with positive real part. The product in frequency variables is
$$
        -\tfrac12 d(\partial_{\omega_1}^2-\partial_{\omega_2}^2)
                              (d\,\widehat f).
$$
All terms except the scalar multiplier $(\omega_1^2-\omega_2^2)/(2d^2)$ are differential operators in physical variables. They vanish at the observed germ on the flat input $f q$. Hence the desired singular kernel is
$$
         -\tfrac12(\partial_1^2-\partial_2^2)\Gamma(Y-Z),          \tag{F7}
$$
where $\Gamma$ is the two-dimensional outgoing Green function for $-\Delta-1$.

Locally, with $d=|Y-Z|$,
$$
       \Gamma=-\frac1{2\pi}\sum_{l\ge0}
            \frac{(-1)^l d^{2l}}{4^l(l!)^2}\log d
                  +\text{analytic function of }d^2 .              \tag{F8}
$$
For clarity the limit of the resolvent kernel used here can be obtained by integrating $e^{i\kappa\sqrt{d^2+t^2}}/(4\pi\sqrt{d^2+t^2})$ over the extra real line. For $\delta>0$ this gives the multiplier $d(\omega)^{-2}$ above by the fundamental solution equation. The tails converge by integration by parts at $\delta=0$ and the local integral has leading singularity $-(2\pi)^{-1}\log d$ by direct integration of $(d^2+t^2)^{-1/2}$ over $|t|\le1$. The radial equation $u''+u'/d+u=0$ has the regular power series displayed as the coefficient of the logarithm, by substitution. Reduction of order via the integral of $1/(d u_{\rm reg}^2)$ gives the logarithmic solution and the analytic remainder. In particular all nonanalytic coefficients in (F8) are real. The leading term in (F7) is
$$
     c_0\big((z-w)^{-2}+(\bar z-\bar w)^{-2}\big),
                \qquad c_0=-1/(4\pi)\ne0 .                       \tag{F9}
$$
For flat inputs the differentiated kernels in this calculation can be applied by cutting the input off near $P$ and taking the limit in every fixed smooth norm. The off-diagonal formulas then integrate absolutely at every fixed Taylor order since (F2) is flat.

## 4. What survives after Helmholtz corrections

Use polynomials depending only on $\xi_2$ of the form
$$
 p(\xi)=\sum_{n\ {\rm even}}(-1)^{n/2} b_n \xi_2^n,\qquad b_n\ge0.
$$
Then $p_{jk}=2^{-n} b_n(-1)^k\binom n j$ for $n=j+k$. The leading contribution to (F3) applied in the first variable of (F7) comes from $l=0$ in (F8) and $a=0$ in (F5). By (F9) it is $2\pi c_0 r^{-1}Q(\xi)$, where
$$
      Q(\xi)=\sum_{n\ {\rm even}}
        2^{-n} b_n\,\frac{n+1}{A_n}
                        (\zeta^{n+2}+\bar\zeta^{n+2}).              \tag{F10}
$$
This contains only the coefficients on the two outer angular frequencies of each homogeneous piece.

We check a uniform error estimate. Use the angular $L^2$ norm on the $R$ circle with measure $d\theta$, $\zeta=R e^{i\theta}$. Up to analytic kernels, (F3) applied to (F7) equals
$$
        r^{-1}(2\pi c_0 Q+E),\qquad
      \|E(R,\cdot)\|_{2}
          \le C\rho^2(1+|\log\rho|)\|Q(R,\cdot)\|_2 ,
                     \quad \rho=|Z|=r/R                         \tag{F11}
$$
for all sufficiently small $\rho$. Constants are independent of polynomial degree. This estimate is for the special polynomials just specified.

Here are details of the bound. For indices $(n,j,k,a,l)$ in (F3),(F5),(F8), put $i=k-a,\ t=j-a$, so $i+t=n-2a$. In (F7) the differential operator is $-(\partial_z^2+\partial_{\bar z}^2)$. Apply the coefficient extraction $[w^i\bar w^t]$ to its action on
$$
  \frac{(z-w)^l(\bar z-\bar w)^l}{4^l(l!)^2}
       \big(\log(z-w)+\log(\bar z-\bar w)\big).
$$
Use conjugate logarithm branches locally, with arguments bounded by a fixed constant at each real point. The common factor, apart from coefficients and possible logarithms, is
$\rho^{2l-2-i-t}$. Multiplication by $r^{n+1}$ gives $r^{-1}R^{n+2}\rho^{2(l+a)}$. We bound the remaining coefficient after (F3),(F5) by
$$
      C^{a+l+1}(1+|\log\rho|)\,2^{-n} b_n\, (n+1)/A_n             \tag{F12}
$$
and the angular frequencies lie within $C(a+l+1)$ of $\pm(n+2)$.

First, if $n\le 4(a+l+1)$, Cauchy estimates on disks of radius $\rho/4$ and the elementary binomial bound prove (F12). The logarithm in the combined expression is real $\log(\rho^2)$ before differentiation. All coefficients have angular frequencies obtained from powers of $z,\bar z$ of total angular order at most $n+2$, apart from this purely radial factor. The frequency assertion follows.

For larger $n$, consider the term with logarithm of $z-w$. Its conjugate power is polynomial so $t\le l$ and $i\ge n/2$. In particular $j\le a+l$ and $k\ge n/2$. For the two $z$ derivatives the absolute coefficient from that factor after removing the radial power is
$$
               l!(i+1-l)!/i!\ \le\ C^{l+1}l! (n+1)^{1-l}.
$$
This is obtained by differentiating $z^l\log z$ a total of $i+2$ times and dividing by $i!$; here $i-l\ge n/4$ up to a fixed numerical adjustment. With the two derivatives in the other variable the bound is even smaller in $n$, allowing the factor $\le l^2$ from the polynomial. The remaining binomial in that variable is at most $2^l$. Using $\binom n j\le(n+1)^{a+l}$, $A_jA_k\ge c\sqrt{n+1}$ and (F5) proves (F12). The angular order differs from one of $\pm(n+2)$ by at most a fixed multiple of $a+l+1$ since $t\le l$. The other logarithm interchanges the roles of $i,t$.

For fixed $a,l$ there are at most $C(a+l+1)$ nonzero choices per $n$ in this estimate, and each output angular frequency is reached by at most $C(a+l+1)$ different $n$. Cauchy–Schwarz and angular Parseval therefore bound their combined norm by
$C^{a+l+1}(1+|\log\rho|)\rho^{2(a+l)}\|Q\|_2$ after taking out $r^{-1}$. Sum over $a+l\ge1$ to prove (F11). The estimate treats all lower radial corrections together with the same fixed nonzero wave number.

## 5. Even test polynomials with large outer-frequency projection

Choose $L$ large and $M_0$ a large fixed integer chosen below. For $0\le j<M_0$ let $L_j=4^j L$, and take $n_j$ the largest even integer at most $\delta L_j/\log^\lambda L_j$ where $\delta>0$ will be small and fixed. Put
$$
          p_L(\xi)=\prod_{j=0}^{M_0-1}(-1)^{n_j/2}
                                   T_{n_j}(\xi_2/L_j),
$$
with the ordinary Chebyshev polynomials. These have the sign pattern before (F10), since the even polynomials have real opposite pairs of zeros, and the product has constant coefficient one.

Their norms in $\mathcal H$ are uniformly bounded. For $|\xi_2|\le L_j$ the factor is at most one. For $R\ge L_j$ its positive log is at most $\delta L_j\log(2R/L_j)/\log^\lambda L_j$. Relative to $R/\log^\lambda R$, the latter is at most $C_\lambda\delta\sqrt{L_j/R}$ by the boundedness of $(1+\log t)^\lambda\log(2t)/\sqrt t$ on $t\ge1$. The geometric sum over $L_j\le R$ is uniformly bounded independently of $M_0$. Choose $\delta$ so the positive log of the product is at most $\Psi(R)/2$.

On the other hand
$$
      p_L(i L/2)=\prod_j\cosh(n_j\operatorname{arsinh}(L/(2L_j)))
                        \ \ge\ \exp[6\Psi(L)]                    \tag{F13}
$$
for all sufficiently large $L$, once $M_0$ is a sufficiently large **fixed** integer. Here the argument denotes the $\xi_2$ variable. Each log factor is at least $n_j L/(4L_j)-\log 2$, and $\log L_j/\log L\to1$ for the fixed finite list. Let $Q_L$ be (F10) with these coefficients. At every $R$, the Fourier coefficients of $Q_L$ are nonnegative, so
$$
             \int \cos^4\theta\, |Q_L|^2\,d\theta
                      \ge (3/8)\int |Q_L|^2\,d\theta .              \tag{F14}
$$
Indeed the Fourier coefficients of $\cos^4$ are also nonnegative. On $L\le R\le L+1$ the value at $\theta=0$ is at least $c L^2 p_L(iL/2)$ by (F10). By Cauchy–Schwarz the angular $L^2$ norm is at least this value times a constant divided by the square root of the degree plus one. The degree is $O(L)$ with fixed constants. Hence, denoting $D_L=\|Q_L\|_{\mathcal H}$,
$$
             D_L\ge e^{4\Psi(L)}
$$
for all sufficiently large $L$. For each fixed $j$ the contribution from $R>L^3$ to $\|(1+R)^j Q_L\|_+$ is $o(1)$, since the coefficients of $p_L$ are uniformly bounded by (K1), those of (F10) cost at most a fixed polynomial in the degree, and $C L\log R=o(\Psi(R))$ uniformly on that tail. The notation $\|\cdot\|_+$ is that of (K1).

## 6. Pairing with a genuine shape control

First use $p=p_L$ and $v=Q_L/D_L$. The test norms are bounded, the physical control norms at every fixed smooth order are bounded for fixed $r$ by (K1) and the factor $e^{-2\Psi}$. The analytic kernels of §3 therefore contribute $O_r(1)$ in (F3), by §2. The nonanalytic kernel in (F8) has real coefficients, so only the projected pressure (F1) enters it. Combining (F1),(F2),(F10)–(F11) and $dZ=r^2 R^{-4}\,d\xi$ gives the leading term of the first part of (F6):
$$
         \frac{2\pi c_0 b r^2}{D_L}
            \int \chi(r/R)W^2(\xi) R^{-3}|Q_L(\xi)|^2\,d\xi .      \tag{F15}
$$
The sign is fixed. On each circle with $\rho=r/R$ small, replacing the pressure by its linear term costs at most a relative $C\rho$ in the angular integral by (F14). In fact $\xi_1^3$ in (F2) gives $\cos^3\theta$ and (F1) supplies $\rho b\cos\theta$ with error $O(\rho^2)$. The test correction in (F11) costs a relative $C\rho^2(1+|\log\rho|)$ by Cauchy–Schwarz and (F14). Thus for sufficiently small fixed cutoff support the errors together are below half the magnitude of (F15). The cutoff can also be placed within $|Z|\le r^\beta$ as in (K4), with $r$ fixed small enough. On every fixed bounded Kelvin disk the polynomial $Q_L$ stays uniformly bounded by (K1) applied to $p_L$ on fixed larger complex disks. By the tail estimate of §5, at least half of $D_L^2$ for large $L$ is in the region where $\chi=1$ and $R\le L^3$. Hence the magnitude of the singular contribution is at least
$$
                                c_r L^{-9}D_L .
$$
There is no inference of growth merely from a norm outside the available test or displacement space. The explicit polynomial control in (F15) is crucial.

The second term of (F6) does not cancel this effect. In fact for any fixed smooth density $g$ and unit test polynomial, the size of $L_{p,r}(\Lambda(f_v g))$ is bounded by
$$
                     C_r\big(1+\|(1+R)^2 v\|_+\big)               \tag{F16}
$$
when $\|v\|_{\mathcal H}\le C$. To see this, use the actual Dirichlet solution with data $f_v g$ and apply the local Green identity with (K2) on a fixed half-ball inside the planar patch, enclosing the cutoff support. The flux at the pole is (F3), since the datum is flat. The outer hemisphere term is bounded by (K6), its fixed-shell variant from coefficient decay, and the physical smooth solution bounds. The plane integral uses the derivative in (K3). In absolute value it is bounded by a constant times
$$
       \int |\xi_1|^3 R^{B-1} e^{-2\Psi(R)}
                          |v(\xi)|\,|p(\xi)+E_r p(\xi)|\,d\xi
$$
on the cutoff range. This proves (F16) by comparison with the square of the regularized weight in (K1) times $(1+R)^2$, followed by Cauchy–Schwarz and (K4). For $v=Q_L/D_L$ the right-hand side of (F16) is $O_r(1+L^6)$ by (K1) and the tail estimate. Take $g=\Lambda(hq)$, which is smooth near the support. This proves divergence of the full mixed response.

Finally the polynomials are even separately. Only their constant-space projections need be removed to give the stated high test and control. The coefficient of the projection of $p_L$ is bounded by its bounded norm. The projection of $Q_L$ on constants also has bounded coefficient: the angular weight has frequencies at most four, so only $n=0,2$ from (F10) can contribute. Subtracting the constant test costs at most $O_r(1)$ by fixed-order physical bounds. Subtracting the constant control costs at most $O_r(1)$ after normalizing by $D_L$. Indeed use Cauchy–Schwarz with (F11), (F14) on the cutoff range $R\ge r/\sup\operatorname{supp}\chi>0$ for the singular part, and (F16) for the other term. Equivalently in (F15) replace one $Q_L$ by a bounded constant and bound by $C_r D_L$ before division. Rescale by a bounded common factor to reach norms at most one. This proves (F4).

## Scope and failed inference

A degree-independent estimate for the planar Kelvin map at a flat germ does not justify a uniformly differentiable perturbation argument in the direction of this nonumbilic quadratic jet. Equation (F4) disproves such a bound on the first curvature derivative **in the same coordinates**, even while the low polynomial components of the tests and controls are absent. It does not give a lower bound for the optimally recalibrated cost in other coordinates, or rule out boundedness at any one nonzero curvature. The planar-patch material is used only for this true physical countertest. It is not proposed as a candidate in a mirror match. The proof uses a real phase and tangent axes chosen once at the old material for (F1), and does not assert that the resulting mirror preserves that particular incident direction.
