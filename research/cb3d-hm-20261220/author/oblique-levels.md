# Instability of a real oblique pole from its phase curves

HM author argument. The later oblique-radial.md removes the threshold (L1), and oblique-circular.md gives further extensions under its own hypotheses. The result (F1) applies to **every physical smooth matching pole**, with no multiplicity bound. Here we drop physical smoothness and obtain another instability test, by going beyond the first shape derivatives. The new test applies to the auxiliary pole equation itself. It is not a claim that any unstable pole supplies the incident plane.

We use the graph, the matrix differentiations (P1)–(P9) of oblique-poles.md and the orthogonal rim of oblique-edge.md. Write $k>0$ for the unperturbed frequency. An upward perturbation means a real smooth graph change supported away from the rim, tending to zero in the smooth topology, with an outgoing pole tending to $k$ from the open upper half-plane. In the results below a single real velocity times small positive parameters suffices.

## 1. Results

Assume first that the pole is simple, with no symmetry restriction on graph variations. Use the fields $V,\psi$ and their traces $\zeta=V|_f$, $q=\psi_{xx}|_f$ from (P4). By (F6), $\psi_x=Z_b$ for a nonzero smooth edge density $b$ and the second edge coefficient $c_b$ in (F2). The smoothness hypothesis on the physical column in the earlier (F1) is not used in that representation. If **no** upward perturbation exists, then

1. On every open rim arc where $b\ne0$ the phase of $b$ is constant.
2. The open set $\Im(\bar b\,c_b)\ne0$ on the rim cannot contain the whole rim or any arc of length strictly greater than $\pi/k$.

By (F3) that open set is nonempty. In particular a complex phase varying along an arc of $b\ne0$, or a nonzero second-coefficient flux on an entire sufficiently long arc, suffices for an upward perturbation, without a smooth physical column. These tests do not exclude a general real pole whose arc set is short.

There is a second result for **any smooth radial graph** on the round disk of radius $R$. Consider any pole in angular order $m\ge0$ at a real $k$ with
$$
                     k^2>\frac{m^2-1/4}{R^2}.                      \tag{L1}
$$
Then there is an upward perturbation, even if other angular orders have poles at the same $k$. The perturbation can be $J$-even. In particular every real radial pole of angular order zero is unstable in this sense. This is a statement about the graph spectrum. The direct obstruction to the horizontal plane for a rotationally symmetric graph already follows from (O4).

## 2. The shape Hessian on an oscillating velocity

On a compact interior wall patch write $\Gamma=\{(f(u),u)\}$, let $A=1+|\nabla f|^2$, and use surface measure $dS=\sqrt A\,du$. Use $\Lambda$ for the ordinary outgoing **Dirichlet-to-normal-derivative** map on the lower domain, with input on the graph and zero exterior-plane data. It is symmetric for the unconjugated pairing, by the bilinear exterior Green identity with odd reflection. Put $C=\partial_k B_{f,k}(V,\psi)\ne0$ and $Q=q/C$.

For a simple pole the local analytic root under real graph perturbations satisfies
$$
                       k'[h]=-\int_D h A\zeta Q\,du .
$$
Consequently if no upward perturbation exists, $\zeta Q$ is real on the patch. For each real velocity the second derivative of $\Im k$ must be nonpositive. For velocities $h_\lambda=a_0\cos(\lambda\phi)$ with fixed real smooth compactly supported amplitude and a smooth real phase with nonvanishing gradient on the support, we claim
$$
  \Im k''[h_\lambda,h_\lambda]
        =2\,\Im\int_\Gamma h_\lambda Q\,\Lambda(h_\lambda\zeta)\,dS
                   +O(\lambda^{-M})                                \tag{L2}
$$
for any fixed $M$. Circle-valued phases with single-valued exponentials work when the frequencies are integral.

Indeed $k'[h_\lambda]$ is rapidly decreasing by integration by parts. Coefficient derivatives of $C$ grow at most polynomially by the finite reduction in (P7), so their contribution is rapidly decreasing. Locally the Eulerian variations of $V$ and $\psi_{xx}$ satisfy (P9), with rapidly small smooth volume loads. For either trace $Z=\zeta$ or $q$, take the exact outgoing Dirichlet solution $Y$ of trace $h_\lambda Z$. By (P5), $-Y_x$ has the required oblique boundary load $(\Delta_u+k^2)(h_\lambda Z)$. The difference from the true Eulerian variation has homogeneous local oblique data, rapidly small smooth volume load and polynomial bounds on a fixed larger patch in a fixed energy norm. The polynomial bounds for the Eulerian variations are given after (P9), and those for $Y_x$ follow by local Dirichlet estimates from the bounded outgoing inverse and a polynomially bounded lifting. The local estimates (P3) bound all higher norms of the difference on smaller patches by the same fixed polynomial power, with constants depending on the norm. In an integral against $h_\lambda$ times a fixed smooth factor it is therefore rapidly small, by repeated integration by parts. Only interior smooth patches are needed.

For the traces the transport terms $h_\lambda V_x,h_\lambda(\psi_{xx})_x$ contribute a real expression by (P1), since $\zeta Q$ is real. The derivative of $A$ is real as well. In $A Y_x=\sqrt A\,\Lambda(h_\lambda Z)+\nabla f\cdot\nabla(h_\lambda Z)$ the two drift products add to a real expression for the same reason. The two conormal terms agree by bilinear symmetry. This proves (L2).

On an open patch where both traces are nonzero write
$$
         \zeta=R_0 e^{i\theta},\qquad Q=\rho R_0 e^{-i\theta},
              \qquad R_0>0,\quad \rho\in\mathbb R\setminus\{0\}.
$$
All differentiation in the following sections is intrinsic to the graph surface unless a volume coordinate is indicated. Set $a=a_0 R_0$.

## 3. Surface energy through inverse frequency

For a smooth phase $\phi$ with $\eta=|\nabla\phi|>0$ on the support of a real amplitude $a$, use the orthonormal frame $n=\nabla\phi/\eta$ and $t$ tangent to its level curves. Write
$$
             L=\operatorname{div}_\Gamma n,\qquad
             d_i=i(\log\eta)\quad(i=n,t).
$$
Here $i(g)$ denotes differentiation along the indicated vector. We use $d_n,d_t$ only, so these indices will not be confused with the imaginary unit. Let $\mathcal S$ be the differential of the outward unit normal on tangent vectors, with entries
$$
              \mathcal S=\begin{pmatrix}\alpha&\beta\\\beta&\delta\end{pmatrix},
                 \qquad H=\alpha+\delta,\quad K=\alpha\delta-\beta^2.
$$
For $F=a e^{i\lambda\phi}$ the real energy $E=\Re\int_\Gamma\bar F\Lambda F\,dS$ has expansion
$$
 \begin{aligned}
 E(\lambda,\phi)&=\lambda E_0+E_1+\lambda^{-1} E_2
                          +\lambda^{-2}E_3+O(\lambda^{-3}),\\
 E_0&=\int_\Gamma \eta a^2\,dS,\qquad
 E_1=-\tfrac12\int_\Gamma\delta a^2\,dS,\\
 E_2&=\int_\Gamma \frac1{2\eta}
     \left\{(t(a)-d_t a)^2+
                \left(\beta^2-\frac{\delta^2+L^2}{4}-k^2\right)a^2\right\}dS.
                                                                    \tag{L3}
 \end{aligned}
$$
All coefficients are unchanged by $\phi\mapsto-\phi$ and the expansion holds under any fixed finite number of smooth phase-parameter derivatives near the chosen phase. The term $E_3$ will only be used by parity and regular dependence.

Here are details of the calculation and error control. Write $r\ge0$ for the inward surface distance in a collar of this patch, temporarily unrelated to the rim coordinate. Set $\tau=\lambda r$. The volume density factor and tangential inverse metric relative to the boundary metric are
$$
 J_r=1-Hr+Kr^2,\qquad
 (1-r\mathcal S)^{-2}=1+2r\mathcal S+3r^2\mathcal S^2+O(r^3).
$$
Use a cut-off expansion $e^{i\lambda\phi}(U_0+\lambda^{-1}U_1+\cdots)$ with $U_0=e^{-\eta\tau}a$. Each successive term solves the ordinary equation $(-\partial_\tau^2+\eta^2)U_j=F_j$ with zero trace at zero, where the right side is an exponential $e^{-\eta\tau}$ times a polynomial in $\tau$ with coefficients supported in the original patch. After removing the exponential the polynomial operator is $-p''+2\eta p'$, invertible from polynomials with zero constant term onto polynomials. This constructs as many terms as needed, with a common collar cutoff equal to one near the graph. Taylor expanding the normal coefficients on the collar, each extra power of $r$ costs $\lambda^{-1}$ times a power of $\tau$, integrable against the uniform exponential. Cutoff derivatives are exponentially small. Thus the residual can be made $O(\lambda^{-M})$ in any fixed Sobolev norm by taking sufficiently many terms, also after finitely many parameter derivatives. Such derivatives cost at most one power of $\lambda$ each before increasing the expansion length. The bounded outgoing Dirichlet inverse on the fixed graph makes the difference from the actual solution rapidly small in local energy to any prescribed order. Green's formula with the same trial as lifting therefore computes the required pairing by the trial volume energy to that order. No estimate like (M2) uniform over varying graphs is needed. The real Laplacian and boundary expansion show that reversing the phase conjugates the trial and preserves this energy.

The leading normal energy for $U_0$ is $\eta a^2$, and terms linear in $U_j$ against $U_0$ in that leading energy vanish for $j>0$ by the ordinary equation. The first correction from the volume and tangential metric is $-\delta a^2/2$. The first correction from tangential amplitude differentiation in this order is purely imaginary before taking real parts. Before optimizing the first normal correction, the inverse-frequency energy from $U_0$ alone is
$$
 \frac1{2\eta}\left[
 |\nabla a|^2-a\nabla a\cdot\nabla\log\eta
 +\tfrac12a^2|\nabla\log\eta|^2-k^2a^2+\tfrac12(\alpha^2+\beta^2)a^2
 \right].
$$
Indeed the quadratic metric coefficient multiplying $\tau^2\eta^2a^2$ is $2K+3(\alpha^2+\beta^2)-2H\alpha=\alpha^2+\beta^2$. Integrating the remaining amplitude term $|\nabla a-\tau a\nabla\eta|^2e^{-2\eta\tau}$ gives the displayed first three terms.

The equation at the next power for $U_1$ has right side, with $z=\eta\tau$,
$$
 F_1=\eta e^{-z}\big[(H-2\alpha z)a+
                i\{2 n(a)+(d_n+L)a-2z d_n a\}\big].
$$
This follows from the first-order normal term $-H\partial_r$ of the Laplacian, the linear metric term $2r\mathcal S$ and the phase derivative $2\nabla\phi\cdot\nabla U_0+(\Delta_\Gamma\phi)U_0$. The inverse-frequency correction to the preceding energy from $U_1$ is minus its leading normal energy. In fact the quadratic term is the norm squared in the form $-\partial_\tau^2+\eta^2$, and the two cross terms with the order-one residual are $-2\Re\int \bar U_1 F_1$ by integration by parts. For a real load $\eta e^{-z}(A_0-2B_0 z)$ the solution is
$$
      \frac{e^{-z}}{2\eta}\big((A_0-B_0)z-B_0 z^2\big),
$$
with leading normal energy $((A_0-2B_0)^2+B_0^2)/(8\eta)$. Thus subtract
$$
 \frac1{8\eta}\left[
     ((\delta-\alpha)^2+\alpha^2)a^2+
                (2n(a)+(L-d_n)a)^2+d_n^2 a^2\right].
$$

For the simplification, the remaining $n(a)$ term inside the common factor $1/(2\eta)$ is $-L a\,n(a)$. Integrating by parts replaces it by $\tfrac12(n(L)+L^2-Ld_n)a^2$. The net expression inside this factor becomes
$$
 t(a)^2-a\,t(a)d_t+\tfrac12d_t^2 a^2
    +\left[-k^2+\tfrac14(2\alpha\delta-\delta^2+2\beta^2)
                   +\tfrac14 L^2+\tfrac12 n(L)\right]a^2 .
$$
The frame identities $\nabla_n n=d_t t$, $\nabla_t n=L t$ follow by differentiating the normalized phase gradient. The Gaussian curvature identity gives
$$
                n(L)=t(d_t)-d_t^2-K-L^2 .
$$
Indeed inserting the frame into $\langle R(n,t)n,t\rangle=-K$ gives this formula. Finally $\operatorname{div}_\Gamma(t/\eta)=-2d_t/\eta$ permits integration by parts of the $t(d_t)$ term, giving exactly (L3).

## 4. Necessary sign on phase levels

For the two oscillations produced in (L2), the terms with doubled phase are rapidly small. Indeed the local trial just constructed reduces them to integrals of compact smooth amplitudes against $e^{\pm 2i\lambda\phi}$, with rapidly small errors. For any smooth real $\rho$ the same trial calculation gives
$$
 \Im\int_\Gamma \rho\bar F\,\Lambda F\,dS
    =\left.\frac1{2\lambda}\partial_s
                   E(\lambda,\phi+s\rho)\right|_{s=0}
           + O(\lambda^{-M}) .
$$
One can see this by differentiating the real trial volume energy and integrating by parts. The trial trace derivative is $i\lambda\rho F$, and the residuals are rapidly small to the required order. This step avoids treating the exact outgoing map as Hermitian.

Consequently (L2) becomes
$$
 \Im k''[h_\lambda,h_\lambda]=\frac1{4\lambda}
    \left.\partial_s\left(
      E(\lambda,\phi+s\rho+\theta/\lambda)
           +E(\lambda,-\phi+s\rho+\theta/\lambda)\right)\right|_{s=0}
                + O(\lambda^{-M}).                                \tag{L4}
$$
The formula uses the fixed amplitude $a$. From the leading term of (L3) and phase parity, the right side equals
$$
        \frac1{2\lambda}\int_\Gamma
           \frac{a^2}{|\nabla\phi|}\,t(\rho)t(\theta)\,dS
                        +O(\lambda^{-2}).                           \tag{L5}
$$
The tangent $t$ corresponds to the phase $\phi$ of the velocity. Under the assumption of no upward perturbation, arbitrary local $\phi,a$ therefore give
$$
                        t(\rho)t(\theta)\le0
                    \quad\text{for every tangent direction }t.      \tag{L6}
$$
Where $\nabla\theta\ne0$, this forces locally $\rho=p(\theta)$ with $p'\le0$. In fact two real covectors whose product is nonpositive on every vector must be oppositely proportional or one zero. The level-coordinate assertion follows by integration. Also $p$ cannot be constant on any open patch. A constant would give $q=\text{constant}\cdot\bar\zeta$, hence proportional Cauchy data of $\psi_{xx}$ and $\bar V$ by (P1). This contradicts the outgoing and incoming uniqueness argument of oblique-poles.md §5.

Use now $\phi=\theta$ on a regular strip of levels with $\rho=p(\theta)$. In (L4) the phase changes are only reparametrizations of the same levels. The leading energy $E_0$ varies linearly, and $E_1$ is unchanged. For $E_2$ the frame is unchanged up to sign and $d_t$ is unchanged with the corresponding choice of tangent. Only the inverse factor $1/\eta$ changes by division by $|\pm1+s p'(\theta)+1/\lambda|$. The two $s$ derivatives of $E_3$ cancel to leading order by parity, contributing $O(\lambda^{-4})$ to (L4). This gives
$$
 \Im k''[h_\lambda,h_\lambda]
   =\lambda^{-3}\int_\Gamma\frac{p'(\theta)}{2\eta}
       \left\{(t(a)-d_t a)^2+
          \left(\beta^2-\frac{\delta^2+L^2}{4}-k^2\right)a^2\right\}dS
                 +O(\lambda^{-4}),
 \qquad \eta=|\nabla\theta|.                                        \tag{L7}
$$
Thus a perturbation with positive second imaginary derivative follows if the leading integral is positive. We use $a=\eta v$ and the coarea change of variables. On a level curve with arclength $l$ the inner integral, apart from the factor $p'(\theta)/2$, is
$$
     \int \left(|\partial_l v|^2+
         \left(\beta^2-\frac{\kappa^2}{4}-k^2\right)v^2\right)\,dl,
       \qquad \kappa^2=\delta^2+L^2 .                               \tag{L8}
$$
Here $\kappa$ is the ordinary spatial curvature of the level curve. In particular a negative value on a regular level arc with $p'<0$, for some smooth compactly supported real $v$, is impossible if there is no upward perturbation. To pass from that arc to (L7), transport $v$ smoothly to adjacent levels retaining the strict sign and multiply by a smooth cutoff of their level parameter. On a closed level the constant function is permitted if the entire level strip is in the region under consideration.

For a restriction to $J$-even perturbations, local tests (L5)–(L7) can be paired with their reflected tests on disjoint patches, for a simple branch in a fixed parity. All conclusions then hold on individual patches disjoint from their images. For an entire closed level or a long connected arc the symmetric restriction would require an admissible symmetric test. The first result in §1 uses unrestricted velocities. The radial argument below treats the symmetry explicitly.

## 5. Consequences at an orthogonal rim

Near an arc of the rim on which $b\ne0$, use the edge variable $r$ of (F4) on the graph. On each compact subarc the expansion there implies
$$
 q=\kappa_0 b\,r^{-5/3}
       \left(1+\gamma_1 r+(c_b/b) r^{4/3}
                       +O(r^{5/3})\right),                           \tag{L9}
$$
with a real nonzero constant $\kappa_0$ and smooth real $\gamma_1$. The error here permits any fixed number of $\ell$ and $r\partial_r$ derivatives.

For the last assertion, subtract the three displayed singular powers of (F2) from $Z_b$ before taking the trace derivative. The remainder $r v_b$ is uniformly $O(r)$ also after tangential $\ell$ differentiation, by one-dimensional Sobolev in $\ell$ and strip $H^2$ embedding in $(\log r,\theta)$ from (F2). The residual of that remainder is $O(r^{-\lambda})$ with $\lambda=2/3$, also after tangential derivatives, and each transverse derivative costs at most one inverse power of $r$. On an annulus of radius $\epsilon$, scale all variables locally by $\epsilon$ in balls of a fixed relative radius small enough to meet at most one face. The scaled residual and every fixed number of scaled derivatives are $O(\epsilon^{2-\lambda})$. The coefficients have uniform smooth bounds, and the homogeneous face conditions are preserved. Local volume and smooth-face elliptic estimates therefore give $O(\epsilon)$ for every fixed number of scaled derivatives of the remainder, by taking sufficiently many Sobolev derivatives. For unscaled $\ell$ derivatives use induction. Their scaled equations also have commutator terms with bounded coefficients times scaled second or first derivatives of previous unscaled tangential orders, hence $O(\epsilon)$, and their zeroth bounds were already given by the strip estimates. This proves the stated differentiated bound and thus (L9).

There is a choice of phase $\theta=-\arg Q$ along small arcs and the graph immediately inside them. It differs from $\arg\zeta$ by a locally constant multiple of $\pi$ where $\zeta\ne0$. On this region write
$$
                      s_0=\zeta/\bar Q .
$$
This ratio is real by the first variation and smooth in the open graph region, including zeros of $\zeta$. It tends uniformly to zero as $r\downarrow0$ on compact subarcs. Indeed $V\in H^1$ gives $V\in L^6$ locally and the smooth-face estimate after scaling on patches of size comparable to $r$ gives $|\zeta|\le C r^{-1/2}$. For that estimate the scaled local $L^2$ norm is bounded by $C r^{-3/2}$ times the unscaled $L^2$ norm, which is at most $C r$ times the $L^6$ bound. The scaled oblique boundary operator has uniform smooth coefficient and ellipticity bounds by (P3).

By (L6), $s_0=1/\rho$ is constant along regular levels of $\theta$ wherever $\zeta\ne0$. This holds on the whole regular region by continuity of its tangential derivative, since $\zeta$ cannot vanish on an open patch. If $\partial_\ell\arg b\ne0$ at a point, (L9) gives a smaller arc with $\partial_\ell\theta$ bounded away from zero and $\partial_r\theta=O(r^{1/3})$. An open set of regular levels therefore reaches the rim transversely, by solving for $\ell$ in terms of $r$ and $\theta$. On all these levels $s_0=0$ by its rim limit. This would force $\zeta$ to vanish on an open patch. Hence the phase of $b$ must be locally constant wherever $b\ne0$.

Now consider a compact subarc of length greater than $\pi/k$ on which $\Im(c_b/b)$ is bounded away from zero, or the entire rim with this property. By the preceding result, with a common choice of phase,
$$
               \theta=\theta_0-\Im(c_b/b)\,r^{4/3}+O(r^{5/3}).
$$
The same scaled derivatives are available as in (L9). Thus small nearby levels on the appropriate side are regular and have graphs $r=r(\ell,\theta)$ with $\partial_\ell r=O(r)$, $\partial_\ell^2r=O(r)$. They converge in $C^2$ to the given rim arc or the whole rim. For a closed rim the phase has a single-valued branch here because $b$ has constant phase. Along these levels $\beta\to0$ uniformly. Indeed on the rim the tangent along the rim and the orthogonal tangent inside the graph are principal directions. The mixed second fundamental coefficient is zero by $f=0$ and $\partial_{n_D} f=1$ constant on the rim, giving $\operatorname{Hess} f(t,n_D)=0$ for its planar unit tangent.

On each connected level $s_0$ is constant. It cannot be identically zero on a strip. Choose a smaller strip where $s_0\ne0$, and there choose a level where $p'<0$ by the nonconstancy assertion following (L6). These choices can be made arbitrarily close to the rim. For an arc longer than $\pi/k$, take a compactly supported smooth test with derivative-energy quotient less than $k^2$, by approximation of the first sine on a slightly shorter subarc. For sufficiently close levels the quotient remains strictly below $k^2$ by a fixed margin, while $\beta^2$ tends to zero. Thus (L8) is negative. For the entire rim one may take a constant along each level. This is again negative even if the rim is short. Both cases contradict (L7). This proves the first result in §1.

## 6. Radial graph with simultaneous angular orders

Use polar angle $\vartheta$ from the $z$ axis and the $J$-even sector. For a radial graph the kernel in each pure cosine order $m$ has dimension at most one. Indeed the primitive injection of (O4) before prescribing its plane maps this kernel into regular planar Helmholtz solutions of that order on the full disk, a one-dimensional space by the radial equation and regularity at the center. A sine pole gives the same cosine pole by rotation. The finite-dimensional kernel has only finitely many angular orders, since projecting onto each order preserves the kernel. Each order has index zero by the same coercive start and compact differences in (O3), restricted to that summand.

If the scalar reduced determinant in the chosen order has order of vanishing at least two, a radial real velocity makes the shape derivative nonzero. Indeed the primal and transposed traces have the form
$$
           \zeta=\zeta_m(r)\cos(m\vartheta),\qquad
              q=q_m(r)\cos(m\vartheta),
$$
where now $r=|u|$. Neither radial factor can vanish on an interval, by the local span argument of (P5). Thus the integral in (P4) is nonzero for a suitable radial bump. The scalar splitting in oblique-flux.md §6 gives an upward perturbation, reversing the sign if needed. This leaves only a simple scalar root in the chosen cosine order.

For radial real variations that root is simple in its invariant summand, so $\zeta_m q_m/C$ must be real if there is no upward perturbation. By (F6), the density of the transposed derivative is a nonzero constant times $\cos(m\vartheta)$. The coefficient $c_b$ is likewise a constant times the same mode by rotational and reflection invariance. By (F3) the ratio of these two constants, in the order $c_b/b$, has strictly positive imaginary part. Thus (L9) for the radial factor $q_m$ shows it is nonzero close to the rim and its phase has nonzero radial derivative there. Choose a smaller open annulus arbitrarily close to the rim with $\zeta_m\ne0$. Write
$$
     \zeta_m=R_m e^{i\theta},\qquad q_m/C=p(\theta)R_m e^{-i\theta},
                         \qquad R_m>0 .
$$
The radial phase $\theta$ is regular. Here the amplitude in (L3)–(L7) is the signed real $a=a_0 R_m\cos(m\vartheta)$, which is allowed even at angular zeros because the displayed factorization is exact and smooth.

To get the sign $p'\le0$ use perturbations $a_0(r)\cos(n\vartheta)$ for arbitrarily large integers $n$. The deformed graph is invariant by rotation $2\pi/n$ and reflection $J$. Use the summand of $J$-even functions whose angular orders are congruent to $m$ or $-m$ modulo $n$. This summand is preserved by the deformation, with the usual rotation-compatible pullback for the volume, because the coefficients are periodic under that rotation and preserve reflection parity. Equivalently one can project onto the pair of rotation characters and then take the reflection-even part. For sufficiently large $n$ this summand contains precisely the one cosine mode from the original kernel. Its root at the base point is simple, even in the presence of poles in other angular orders.

The polynomial bounds in (L2) remain uniform along this sequence of summands. At the base point use the inverse on fixed complements of **all** kernel and transposed kernel directions, choosing Fourier-compatible complements by mode. On the selected summand the restriction of this one inverse solves the complementary equation because the projections commute with the block decomposition, and all other singular orders are absent. The same fixed normalization of the single kernel direction is used for every $n$. Differentiating along the velocity then costs at most a fixed power of $n$ through the fixed-order form and local estimates, exactly as in (P7)–(P9). The first root derivative is zero here by angular orthogonality. All local differentiations used in (L2) are valid because the projected solutions solve the full differential equations, the forms having no coupling to the complementary angular sectors. This justifies (L5) for $\phi=\vartheta,\lambda=n$. The local phase calculations on the annulus agree on overlaps since only the phase derivatives and single-valued exponentials are used.

The tangent $t$ in (L5) is meridional. Thus $t(\rho)t(\theta)=p'(\theta)|\nabla\theta|^2$, so arbitrary radial localizations give $p'\le0$. Constancy on an interval is impossible by the outgoing and incoming argument after (L6), so choose a smaller annulus with $p'<0$. We can now apply (L7) using only radial velocities $a_0(r)\cos(\lambda\theta(r))$ in the original pure cosine summand. Its level curves are circles. One has $\beta=0,\ \kappa=1/r$ and $\eta=|\nabla\theta|$ is constant on each level. Choosing $a_0$ so that $a=\eta v$ with $v$ a radial cutoff times $\cos(m\vartheta)$, the energy in (L8) is its squared level norm times
$$
                         \frac{m^2-1/4}{r^2}-k^2 .
$$
This is strictly negative near $R$ under (L1). Equation (L7) now gives an upward perturbation, proving the radial result.

## 7. Remaining scope

The high-frequency argument concerns a genuine Hessian sign required by a one-sided local bound on the imaginary parts of poles. It does not differentiate a reality relation as if it held on an open family of real poles. It uses a second variation even when the first variation is real in every tested direction.

In the general simple case the second-coefficient flux in (F3) is only an integrated positive quantity, so the long-arc alternative need not follow from it. In the radial case the inequality reverses on circles near the rim when $k^2<(m^2-1/4)/R^2$. The separate third-order calculation in oblique-radial.md covers those orders. The proof would still require an **independent exclusion** of upper poles arbitrarily near the real axis to convert instability into exclusion of the corresponding real poles. The strict bound in (S1) leaves just that region open.
