# Escape from the whole ball of radius $C/\epsilon$

This strengthens (E2) of [pressure-back-escape.md](pressure-back-escape.md) from moving angular windows to all angles at once. We use (E1), the physical and radial estimates in §§1–4 there, and the maximal estimate proved in §5 there using Du–Guth–Li. The discrete layer argument of §6 there is replaced by a proof allowing continuous distributions of layer times. No compactness of the rescaled wall charts is assumed.

## 1. Statement

Use precisely the problem and hypotheses of §1 of pressure-back-escape.md. In particular the incident plane is the original one of coefficient one and the complex far-field equality is exact. All radii below are in units $k=1$. Let $\epsilon=1-\pi^2/W^2$ for the maximum radial difference $W$ and put $R=1/\epsilon$. Then on every sequence of matching positive radial half-turn graphs with transverse seams and $\epsilon\to0$, for each fixed $C<\infty$,
\[
      \frac1N\int_{Q\cap\{r\le CR\}}r|w|^2\,dx
                              \longrightarrow0,\qquad
                   N=\int_Q r|w|^2\,dx .                            \tag{A1}
\]
This conclusion does not presume a fixed fraction in any one angular aperture or any one annulus.

The proof uses three facts. The incoming part of the zero-extended exterior field has a scale-invariant bulk bound. The selected signed conormal of each real upper wall has a first radial sine profile. When assembled by time intervals, the profiles have orthogonal increments in the limit since there is only one radial chamber interval on each occupied ray. Finally, the actual solid fills every such ray after that interval has passed. Orthogonality with those shadows forces an energy drop even if no individual interval has a limiting atom.

## 2. Scales and angular spaces

We retain the notation of (E1)–(E3). Let $w^\#=w+w\circ\mathscr R$, a sum with disjoint supports. Write $F^s=Z-p$ for the difference of the zero-extended common exterior total and the incident plane. Then, with $\beta=(\Delta+1)Z$,
\[
 \begin{split}
 &\int (|F^s_r-iF^s|^2+(1+r)^{-2}|F^s|^2)\,dx\le C_1 N,\qquad
                                  R^2/N\longrightarrow0,\\
 &\int r|\nabla_\omega w^\#|^2\,dr\,d\omega\le C_1 N/R,\qquad
     \int (|\partial_r(r^{3/2}w^\#)|^2-\lambda r^3|w^\#|^2)
                     \,dr\,d\omega\le 2N/R,\qquad
                                \lambda=\pi^2/W^2 .                 \tag{A2}
 \end{split}
\]
The second integrand in the last line has nonnegative integral along each ray. We have $\int r^3|w^\#|^2dr\,d\omega=2N$. The compact radial part $r\le 2 R^{1/4}$ contributes $o(N)$, by the spherical Poincaré estimate $\int|w^\#|^2d\omega\le\int|\nabla_\omega w^\#|^2d\omega$ applied separately to the two disjoint rooms, and (A2).

Take all dyadic $S$ with
\[
                   R^{1/4}\le S\le 4(C+1)R.
\]
For each such $S$ take the unit sphere with metric multiplied by $S$, so area is $dQ=S\,d\omega$, gradient norm is $|\nabla_Q|=S^{-1/2}|\nabla_\omega|$ and $\Delta_Q=S^{-1}\Delta_\omega$. In formulas depending on $S$ write
\[
          s=r/S,\qquad t=1/s,\qquad \alpha_S=\sqrt N/S .
\]
Time increases toward the solid. At a fixed compact interval $0<a\le t\le b<\infty$, the corresponding physical radial ranges $S/b\le r\le S/a$ have overlap bounded just by $a,b$. For intervals $[a,2a]$ the overlap is at most two almost everywhere, independently of $a$. This prevents any factor equal to the number of scales.

Define on each sphere, with $x=r\omega$,
\[
  H_S=\frac{s}{\alpha_S}e^{ir}F^s(x),\qquad
  J_S=\frac{s}{-2i\alpha_S}e^{ir}(F^s_r-iF^s)(x).
\]
Use the same letters for functions expressed in $s$ and $t$. Equation (E6) now reads
\[
 \left(\partial_t-\frac i2\Delta_Q+
            \frac1{2iS}\partial_t(t^2\partial_t)\right)H_S
             =\frac{S s^3}{2i\alpha_S} e^{ir}\beta(r\omega).         \tag{A3}
\]
This follows directly from the equation for $rF^s$ with $r=Ss$, $t=1/s$. In the measure $dt\,dQ$ the right side acts on a test $\Phi(t,\omega)$ as
\[
         \frac1{2iS\alpha_S}\int e^{ir}\Phi(t,\omega)s^{-1}\,d\beta .
                                                                    \tag{A4}
\]
We use bilinear pairings when writing tests this way, and the usual complex Hilbert inner product linear in the first variable elsewhere.

For every $a>0$ the first line of (A2) yields
\[
       \sum_S\int_a^{2a}\|J_S(t)\|_{L^2(dQ)}^2\,\frac{dt}{t^2}
                                               \le C_2             \tag{A5}
\]
with absolute $C_2$, since $dx=S^2s^2ds\,dQ$ and the radial intervals have bounded overlap. On each fixed compact time interval,
$\sum_S\int\|H_S/S\|_2^2dt\le C_{a,b}$.
Moreover
\[
                   J_S=H_S-\frac{i}{2S}(t^2\partial_t+t)H_S .
\]
Substitute this relation twice to replace $H_S$ by $J_S$ in weak pairings against tests with uniformly bounded summed squared norms of their first two time derivatives and themselves, compactly supported in the time interval. The summed errors are $O_{a,b}(1/\min S)$ by Cauchy–Schwarz, first using (A5), then the bound on $H_S/S$. In particular the last differential term in (A3) tends to zero when the test family has four such time derivatives. This replacement will always be used before taking a weak limit.

## 3. The signed conormal for test families of bounded summed cost

The following estimate allows tests spread over a growing angular area and a growing number of scales. Define on the scaled sphere
\[
         Y_S(r,\omega)=w^\#(r\omega)/\alpha_S,\qquad
 P_{I,S}(\omega)=-\frac1\pi\int_{\{r:S/r\in I\}}
                                  s e^{ir}Y_S(r,\omega)\,dr,
                                                                    \tag{A6}
\]
for a compactly contained time interval $I\subset(0,\infty)$. The same notation will be used for half-open intervals. Define the positive measure
\[
     \mu_R(I)=\sum_S\int_{\{S/r\in I\}}
                    (|Y_S|^2+|\nabla_Q Y_S|^2)\,dr\,dQ.
\]
On any compact time interval this is bounded by a constant depending only on the interval and the fixed $C$ in (A1). Indeed the mass part is bounded by a constant times $\sum_S\int_{\{S/r\in I\}}r^3|w^\#|^2dr\,d\omega/N$. The angular part costs at most
\[
        \frac{C_I\max S}{N}\int r|\nabla_\omega w^\#|^2dr\,d\omega
                                     \le C'_I .
\]
Use bounded overlap and (A2). By interval length at most four,
\[
                   \sum_S\|P_{I,S}\|_{H^1_Q}^2\le C_{a,b}\mu_R(I)
                       \quad(I\subset[a,b]).                       \tag{A7}
\]
The radial selection in (A6) has no angular derivative.

### 3.1. The test estimate

Take smooth tests $\Phi_S(t,\omega)$ supported in a fixed compact time interval, with
\[
          \sum_S\sum_{j=0}^4\int
                  \|\partial_t^j\Phi_S\|_{H^5_Q}^2\,dt\le C_3 .
\]
Sobolev norms here use covariant angular derivatives in the scaled sphere metric. We claim
\[
 \begin{split}
 \sum_S\frac1{2iS\alpha_S}\int e^{ir}\Phi_S(t,\omega)s^{-1}\,d\beta
      =-\frac1\pi \sum_S\int
                s e^{ir}Y_S(r,\omega)\Phi_S(S/r,\omega)\,dr\,dQ+o(1).
 \end{split}                                                        \tag{A8}
\]
This is the global version of (B14)–(B16) of pressure-back.md with phase $e^{ir}$. We detail why the errors are uniform in the summed norm.

Use a slightly larger compact time interval. On each ray whose room meets it the radius is comparable to $S$ over the entire room, enlarging the interval again by a fixed margin if necessary. Write $a_0,b_0,d_0$ for the $L^2(dr)$ norms of $Y_S,\partial_rY_S,\nabla_QY_S$ on these rays, respectively, and $e_0^2=b_0^2-\lambda a_0^2$. In estimates of these angular norms restrict to the contributing rays. Then
\[
 \sum_S\int (a_0^2+b_0^2+d_0^2)\,dQ\le C_4,\qquad
                        \sum_S\int e_0^2\,dQ=o(1).                 \tag{A9}
\]
For $b_0$ use $\int|\partial_r(r^{3/2} w^\#)|^2dr\,d\omega\le 2N$ and comparability. For the deficit compare the corresponding radial integral for $r^{3/2}Y_S$ with $b_*^3 e_0^2$, where $b_*=\max(a,b)$ is the upper radius. Their difference on a contributing ray is at most $C S^2(a_0^2+b_0^2)$ by the product rule and length bound. Divide by $b_*^3\asymp S^3$ and sum using (A2), $dQ=S\,d\omega$, and bounded overlap. This costs $O(R^{-1}+(\min S)^{-1})$.

Choose a positive smooth angular bound $B_S$ for $|\Phi_S|+|\partial_t\Phi_S|+|\nabla_Q\Phi_S|$ at every time, with
\[
              |\nabla_Q B_S|\le C B_S,\qquad
                    \sum_S\int B_S^2\,dQ\le C_5.
\]
Omit identically zero tests. For instance square the test and its derivatives through two time and four angular derivatives, sum and integrate in time, convolve angularly with the kernel $\exp(-\sqrt{1+S|\omega-\omega'|^2})$, and take the square root times a constant. The kernel is bounded below on unit balls in the scaled metric, has bounded integral and bounded logarithmic gradient. Local Sobolev inequalities on unit balls with uniformly smooth scaled coordinates, together with the one-dimensional time inequality, give the desired majorant.

In the selector of (B12) use $Y_S$ and a **variable** denominator $\delta B_S+a_0$ for a fixed $\delta>0$. Use a radial cutoff on $Y_S$ equal to one on all contributing intervals and supported in a slightly larger time window. This introduces no angular derivative. Denote the selector and its lost factor by $f_0,l$ as there. On the chosen window
\[
 \begin{gathered}
 |f_0|+|l|+\|(\partial_r f_0)\|_{L^2(dr)}\le C,\qquad
          |l|a_0\le C(\delta B_S+e_0),\\
       B_S(|\nabla_Q f_0|+|\nabla_Q l|)
                             \le C(B_S+\delta^{-1}d_0).             \tag{A10}
 \end{gathered}
\]
These follow from the first-sine and quotient estimates of (B12), with the derivative on $B_S$ controlled by its logarithmic gradient. No spatial derivative of a radial endpoint is taken.

Use a fixed smooth compactly supported time cutoff times $B_S|l|$ as the nonnegative Kato test for the real and imaginary parts of $Y_S$. The cutoff is one on the support of $\Phi_S$. After division by $S$, physical volume is $s^2dr\,dQ$. The summed mass term costs at most
$C\sum_S\int B_S(\delta B_S+e_0)\,dQ\le C'\delta+o(1)$.
Radial cutoff derivatives cost $O((\min S)^{-1})$. The angular terms cost $O_\delta((\min S)^{-1})$ by (A9)–(A10), since each physical angular derivative costs $O(S^{-1/2})$ in the scaled metric. Thus the upper endpoint lost with factor $l$ costs $C'\delta+o_\delta(1)$ in (A8).

The selected weak pairing with $(\Delta+1)Y_S$ uses $e^{ir}\Phi_S(t,\omega)s^{-1} f_0$ and kills the lower conormal. The angular terms cost $O_\delta((\min S)^{-1})$ by the same estimates. Use (B14)–(B16) on each ray, with radial volume weight $s^2$, exponential $e^{ir}$, and smooth amplitude $\Phi_S/s$. The amplitude is bounded by $C B_S$ and its radial derivative by $C B_S/S$. The replacement of the exact field by its first sine, integration by parts of the sine on its own interval and replacement of the endpoint load by the integral against $e^{ir}$ cost at most
\[
        C B_S\left(e_0+(\epsilon+S^{-1})a_0+\delta B_S\right)
\]
per ray. Here the $O(\epsilon)$ comes from $W-\pi$, and the estimate for intervals shorter than $\pi/2$ uses $a_0+b_0\le C e_0$. The scalar factor $-2i/\pi$ in (B16) is now multiplied by $1/(2i)$ from (A4). Summing the errors by (A9), passing to the limit at fixed $\delta$ and then letting $\delta\downarrow0$ proves (A8). In particular no estimate involving the unweighted angular area of all the supports was needed.

## 4. A common Hilbert space for the angular limits

We spell out the construction to avoid assuming strong compactness of fields on a growing sphere. For each $S$ put $\ell=S^{1/8}$ and cover the scaled sphere by normal-coordinate disks of radii $O(\ell)$ with bounded overlap and smooth real cutoff functions $\chi_j$ satisfying
\[
     \sum_j\chi_j^2=1,\qquad |\nabla_Q^m\chi_j|\le C_m\ell^{-m}.
\]
For example take a maximal $\ell$-separated set, use fixed rescaled bumps through radius $2\ell$, and divide by the square root of their sum of squares. The bounded overlap follows by comparison of disk areas. One may use the tangent projection chart of (E6) at each center on a disk of radius $4\ell$. Its metric is $I+O(\ell^2/S)$ with derivatives of order $m\ge1$ bounded by $C_m\ell^{2-m}/S$ there. Extending by zero in each chart, the map
\[
     \mathcal I_S g=\big(\chi_j g\,(\det g_{\rm chart})^{1/4}\big)_j
\]
is an isometry into a finite orthogonal sum of planar $L^2$ spaces. Here $g_{\rm chart}$ denotes the metric matrix. Use $\mathcal I_R=\bigoplus_S\mathcal I_S$ for the whole family, with target $\mathcal H_R$. Write $\mathcal S(t)$ for the free planar Schrödinger group $e^{it\Delta/2}$ acting separately on every summand, and $\Delta_{\rm pl}$ for its spatial Laplacian. The direct sum and its operators depend on $R$ even when omitted. By the product rule and bounded overlap $\mathcal I_R,\mathcal I_R^*$ preserve every fixed nonnegative integer Sobolev order with bounded norm. Also
\[
   \left\|\Big(\bigoplus_S\Delta_Q\Big)\mathcal I_R^* g
                 -\mathcal I_R^*\Delta_{\rm pl} g\right\|_2
      \le C\max_S(\ell^{-1}+\ell^2/S)\|g\|_{H^2}\ =o(1)\|g\|_{H^2}.
                                                                    \tag{A11}
\]
Indeed derivatives of the cutoff cost $O(1/\ell)$, and the coefficients of the Laplacian and the Jacobian multipliers have the above metric errors. This estimate is for the **tests**, so no second angular derivative of a physical field is required.

Pass to a subsequence with $\mu_R$ converging vaguely to a locally finite measure $\mu$ on $(0,\infty)$. Let $\mathcal T$ be a countable dense time set without atoms of $\mu$. For $I=(a,b]$ with endpoints in $\mathcal T$ define the vector
\[
                           P_{I,R}=\mathcal I_R(P_{I,S})_S.
\]
Use the same letters for finite disjoint unions of these intervals. These vectors are bounded in $H^1$ for each fixed $I$. For a fixed finite partition into time intervals, at almost every point of every planar summand at most two of the $P_{I,R}$ or their first derivatives can be nonzero when $R$ is large. Indeed on the time range involved the interval of occupied radii has time length $O(1/S)$, whereas the partition is fixed before taking $R\to\infty$. The same holds for gradients by locality. The $L^2$ overlap at adjacent partition points tends to zero, since it is bounded by a constant times the measure $\mu_R$ in shrinking neighborhoods of nonatom endpoints, by the raywise Cauchy–Schwarz bound in (A7).

### 4.1. Diagonal limit construction

Take all $P_{I,R}$, also their smooth planar Fourier low-pass cutoffs at positive integer frequencies, and their propagations by rational times. This is a countable list of vector sequences, each bounded in $H^1$. Extract a subsequence with all pairwise inner products converging. The linear span with these limiting inner products, quotiented by vectors of zero norm and completed, is a separable Hilbert space $\mathcal H$. Denote the vectors represented by $P_{I,R}$ by $P_I$. Rational propagations are unitary in the limit. Since
$\|(\mathcal S(t)-1)g\|_2\le C\sqrt{|t|}\|\nabla g\|_2$,
they extend to a strongly continuous unitary group $\mathcal S(t)$ for all real $t$, agreeing on the generators with the limits of the corresponding propagated sequences. The smooth low-pass generators and their finite linear combinations are dense by the $H^1$ bounds. In particular
\[
     \langle P_I,P_{I'}\rangle=0\quad(I\cap I'=\varnothing),\qquad
                \|P_I\|^2\le C_{a,b}\mu(I)\quad(I\subset[a,b]).     \tag{A12}
\]
The increments are additive by construction.

After a further diagonal extraction let $U(t)$ denote the projection of the weak time limit of $\mathcal I_R(J_S(t))_S$ onto $\mathcal H$. More precisely, take the limits of time integrals of pairings against the listed sequences times scalar tests from a countable dense family on each compact interval. By (A5) these functionals on finite test sums are bounded by the corresponding limiting Hilbert-space $L^2$ norm times a constant. The Riesz representation gives $U\in L^2_{\rm loc}((0,\infty);\mathcal H)$, compatible on overlaps, with
\[
                 \int_a^{2a}\|U(t)\|^2\,dt/t^2\le C_2
                         \quad\text{for dyadic }a>0.               \tag{A13}
\]
This definition also tests against $t\mapsto \mathcal S(t)g_R$ for any listed sequence and scalar smooth time cutoff. Indeed the $H^1$ bounds give uniform approximation on compact intervals by step functions in time with rational propagations. We do not require convergence of the full angular field in norm.

### 4.2. Orthogonality after passage through an interval

For $I=(a,b]$ as above we have
\[
                       \langle U(t),P_I\rangle=0
                           \quad\text{for a.e. }t>b .               \tag{A14}
\]
In fact if $P_{I,S}(\omega)\ne0$, at some earlier time in $I$ the ray met the room, so at time $t>b$ it is strictly inside $O$. There
\[
              J_S=-\frac{s(1-\omega_3)}{2\alpha_S}
                                      e^{i S s(1+\omega_3)} .
\]
Integrate against a fixed smooth time test supported after $b$ in a compact interval. The result is bounded by $C\alpha_S^{-1}(1+S(1+\omega_3))^{-1}$ by integration by parts in $s$. The last factor has uniformly bounded $L^2(dQ)$ norm since $dQ=S\,d\omega$. Moreover $\sum_S\alpha_S^{-2}=\sum_S S^2/N\le C' R^2/N\to0$ by (A2). Using the isometry, Cauchy–Schwarz and (A7) proves (A14). This is where the actual incident plane and the filled solid, together with (E1), fix the sign of the limiting energy comparison.

## 5. The limiting evolution

For intervals with endpoints in $\mathcal T$ we will construct
\[
                         A_I=\int_I \mathcal S(-t)\,dP(t)
\]
by norm convergence of sums in $\mathcal H$. The notation $dP$ refers only to the additive increments $P_I$. Neither finite total variation nor a discrete time partition of the source is assumed.

### 5.1. Uniform summation control

For a fixed partition by good endpoints in a bounded time interval $[a,b]$, write $I_j$ for the pieces or any subfamily of them. For tags $u_j,v_j\in[a,b]$ with $|u_j-v_j|\le h$, the planar estimate underlying (E17) gives
\[
       \left\|\sum_j(\mathcal S(-u_j)-\mathcal S(-v_j))P_{I_j}\right\|
             \le \rho_{a,b}(h)\,\mu\Big(\bigcup I_j\Big)^{1/2},
                        \qquad \rho_{a,b}(h)\to0\quad(h\to0).       \tag{A15}
\]
If all tags lie within a single time interval of length $h$ and $v_j=v$ is common, we also have the bound
\[
        \left\|\sum_j(\mathcal S(-u_j)-\mathcal S(-v))P_{I_j}\right\|
                     \le C_{a,b}\sqrt h\,
                                  \mu\Big(\bigcup I_j\Big)^{1/2}.   \tag{A16}
\]
To verify both estimates first work in $\mathcal H_R$ with the partition fixed. The maximal-function proof of (E17) applies also when there is overlap at most two of the gradient supports, with an extra factor $\sqrt2$ by pointwise Cauchy–Schwarz. Direct sums of the plane estimates have the same bound by summing squares. The summed squared gradient norm is bounded by $C_{a,b}\mu_R(\bigcup I_j)$ by (A7) and the chart bounds. This proves (A16) upon taking the limit. For (A15) use the dyadic dual proof of (E17) with the supremum of differences of propagators at times in $[-b,-a]$ at distance at most $h$. At dyadic frequencies $K\ge1$ the bound after transferring a derivative is $C_{a,b} K^{\gamma-1}$ with $\gamma<1$ by (E18), uniformly in $h$. At $K<1$ it is $C_{a,b}K$ by integration of the time derivative. At every fixed $K$ the bound tends to zero by writing the difference as an integral of the time derivative over length at most $h$. Its supremum over the fixed time range has finite $L^2$ bound at that frequency, for example by one further time derivative and unitarity. Dominated summation over frequencies proves (A15). All constants are independent of the partition after taking $R\to\infty$ with that partition fixed.

If a tagged partition of $I$ is refined, its sum $\sum \mathcal S(-u_j)P_{I_j}$ changes by at most the right side of (A15) with $h$ its mesh, by additivity. Common refinements give the norm limit $A_I$, additive on intervals with good endpoints. By (A16) and (A12), for any $v\in\bar I$,
\[
 \|A_I-\mathcal S(-v)P_I\|\le C_{a,b}\sqrt{|I|}\,\mu(I)^{1/2},
                 \qquad \|A_I\|\le C'_{a,b}\mu(I)^{1/2}.           \tag{A17}
\]
On a fixed compact time interval starting at a good endpoint $a$, $t\mapsto A_{(a,t]}$ has a right-continuous extension with left limits. Follow good endpoints from the right or left and use the last estimate and local finiteness. At a good endpoint the two limits agree.

### 5.2. Identification by smooth propagated tests

We assert, with a constant $V_a$ depending on the compact interval,
\[
          V(t):=\mathcal S(-t)U(t)=V_a+A_{(a,t]}
                                \quad\text{for a.e. } t\in(a,b).   \tag{A18}
\]
To prove it let $g_R$ be a smooth low-pass generator or a finite linear combination of such generators, also allowing rational propagations. These are uniformly bounded in every fixed Sobolev order, and represent a dense family of $g\in\mathcal H$. In (A3) use as a Hilbert-space test
$\psi(t)\mathcal I_R^*\mathcal S(t)g_R$
with real $\psi\in C^\infty_c((a,b))$. For bilinear pairings take its complex conjugate. The radial second derivative term vanishes as explained after (A5), and $H_S$ may be replaced by $J_S$ in the remaining weak tests. By (A11) and uniform Sobolev bounds the commutator error tends to zero against $J_S$. The Schrödinger terms cancel, leaving in the limit
\[
                 -\int\psi'(t)\langle V(t),g\rangle\,dt .
\]
On the right side apply (A8). Replace the time of the test in each fixed partition interval $I_j$ by a tag $u_j$ there, leaving the radial integral in (A6) unchanged. This replacement costs at most $C_g$ times the mesh. Indeed the time derivative of the test has a majorant of bounded summed squared norm as in §3, and the $L^2$ angular norm of the integral of $|Y_S|$ in the testing window is bounded in square sum by the length bound and $\mu_R$. Passing first in $R$ gives, up to this error,
\[
                   \sum_j\psi(u_j)
                         \langle\mathcal S(-u_j)P_{I_j},g\rangle .
\]
The cumulative sums at all partition endpoints differ from the corresponding $A_{(a,t]}$ by at most $C\rho_{a,b}(\text{mesh})$ by (A15) applied to refinements. With right endpoint tags, summation by parts and bounded variation of $\psi$ therefore give the limit
$-\int\psi'(t)\langle A_{(a,t]},g\rangle\,dt$.
This proves (A18) by density. These representatives agree on overlapping intervals by right continuity. In particular $U(t)$ also has a right-continuous representative with left limits. Equation (A14) now gives
\[
              \langle V(b'),\mathcal S(-b')P_{(a',b']}\rangle=0
                 \quad\text{for all good }a'<b'                    \tag{A19}
\]
by taking times from above.

## 6. Energy drop and conclusion

For a partition of $[a,b]$ by good endpoints, with pieces $I_j=(u_{j-1},u_j]$, telescope (A18) using the right endpoints:
\[
 \|V(b)\|^2-\|V(a)\|^2=
       2\Re\sum_j\langle V(u_j), A_{I_j}\rangle
                          -\sum_j\|A_{I_j}\|^2 .                    \tag{A20}
\]
By (A17) and orthogonality (A12) the second sum tends to $\|P_{(a,b]}\|^2$. For the first, by (A19) replace $A_{I_j}$ by $A_{I_j}-\mathcal S(-u_j)P_{I_j}$. The sum of the norms of these errors is bounded by $C_{a,b}\sqrt{b-a}\,\mu((a,b])^{1/2}$ by (A17). The vectors $V(u_j)$ can be uniformly approximated, to arbitrary accuracy, by a fixed step function in time since $V$ has both one-sided limits. For each constant piece of that function the sum of the error vectors tends to zero in norm by (A15) applied to refinements of the corresponding subfamily. This bound applies even when a step discontinuity occurs at a non-good time, since only the union of partition pieces whose right endpoints fall in the step is used. Singletons can be included as separate steps. Thus the first sum in (A20) tends to zero. We obtain
\[
                    \|U(b)\|^2-\|U(a)\|^2=-\|P_{(a,b]}\|^2          \tag{A21}
\]
for all good endpoints.

Consequently the norm of the representative is nonincreasing by density and right continuity. The dyadic bound (A13) as $a\downarrow0$ forces it to vanish identically. Every $P_I$ with good endpoints is therefore zero.

If (A1) failed, take a subsequence with a fixed positive fraction of $N$ in $2R^{1/4}\le r\le CR$ by §2. Each such radius is covered at some dyadic $S$ with $1\le t=S/r\le2$. Choose good endpoints $a<1$ and $b>2$ and $I=(a,b]$. For each $S$ and each direction with room meeting $1\le S/r\le2$, the entire room interval lies in $I$ in the time variable for large $R$. On those directions the same sine calculation as in (E8) gives
\[
  \left|\ |P_{I,S}|-
        \frac{b_*}{S\sqrt{2\pi}}a_0\right|
             \le C\big(e_0+(\epsilon+S^{-1})a_0\big).
\]
Here replacing $s$ in the radial integral by $b_*/S$ costs $O(a_0/S)$, and $b_*/S$ on these rays is bounded below by a fixed positive constant. The summed squared errors tend to zero by (A9). But the summed integrals of $a_0^2$ on the indicated directions are bounded below since
\[
           |Y_S|^2\,dr\,dQ
                =\frac{S^3}{N}|w^\#|^2\,dr\,d\omega
\]
and the dyadic bands cover the fixed fraction of $N$. Thus $\liminf\|P_{I,R}\|_{\mathcal H_R}>0$, contrary to $P_I=0$. This proves (A1).

The limit construction retains the whole complex first-sine profile, including all modes before the radial energy estimate. It does not use a common limiting wall or an additional illumination. The restriction to scales $S=O(R)$ was used explicitly in (A7) through $S D/N$, and in (A14) through $\sum S^2/N$. Extending to arbitrary large scales would require additional control. This author derivation has no formal review verdict.
