# N231. One-sided finite-order wall tests without an imposed mass bound

Fix a positive real mass $m$ and write
\[
   R(a)=(H+a^2)^{-1},\qquad \Gamma=\text{trace on }\partial B
\]
with the **inner** Dirichlet exterior $G=G_A$ as in N229. Denote by $\mathcal V_n$ all finite sums of
\[
     R(m)^j\Gamma^* h,\qquad 1\le j\le n,\quad h\in C^\infty(\partial B).
\]
Extend these functions by zero through $A$. The power acts on the surface load by the Dirichlet form, giving $H^1_0(G)$ fields with exponential decay. Indeed local elliptic estimates and cutting off beyond a housing reduce the tail to derivatives in $a$ of compact-source free Yukawa potentials. Use the first slot conjugate-linear. Put $r=|x|$ at any chosen center and set
\[
 K_n=\sup_{0\ne v\in\mathcal V_n}
 \frac{|\langle v,p\rangle|^2}
      {\|e^{-ikr}v\|_{\dot H^{-1}(\mathbb R^3)}^2}.
\]
The denominator is the ordinary Newton energy of the displayed modulated source. All tests use the real positive $m$, the complete walls and the original $p=e^{ikd\cdot x}$. No shell eigenfunction, external scattering amplitude or outgoing solution is needed in the definition.

Let $\mathcal H$ be as in N229, with $\inf\varnothing=+\infty$. Then
\[
 \boxed{\displaystyle \lim_{n\to\infty}\frac{K_n}{n}
       =16\pi^2\,\frac{2m}{m^2+k^2}\,\inf_{\eta\in\mathcal H}\|\eta\|^2 .}   \tag{1}
\]
The zero-rate case has the stronger conclusion $K_n\uparrow K_\infty<\infty$. In that case a pure match is forced, and with $s=U_A-p$ on $G$,
\[
 K_\infty=\int_G|\nabla(e^{-ikr}s)|^2
             +\int_A|\nabla h|^2,                                      \tag{2}
\]
where $h$ is the harmonic extension in $A$ of $-e^{-ikr}p$ from the full wall. In particular an unbounded sublinear sequence of these monotone costs cannot occur. The signed choice of the phase in the **denominator** determines which incidence is tested. Real masses alone in an unmodulated $L^2$ metric did not select that incidence.

Work in the energy norm $E(g)=\|\nabla(e^{-ikr}g)\|_2^2$ on the whole space with $e^{-ikr}g\in\dot H^1$ in the $L^6$ convention. In particular $\|g/r\|_2\le2\sqrt{E(g)}$ by Hardy's inequality. A preliminary consequence of the estimate below is that each $K_n$ is finite. By Hilbert space duality $K_n$ is exactly the least $E(g)$ subject to
\[
       \langle v,p+g\rangle=0\quad(v\in\mathcal V_n).
                                                                    \tag{3}
\]
There is no other norm or pointwise growth condition. The unitary identification is multiplication by $e^{-ikr}$. Extend the prescribed functional on the span of the modulated tests by continuity and use the Riesz representation on its closure.

## Uniform control of the unbounded end of a test

Here is the required estimate for (3) and for the upper bound. Each $v\in\mathcal V_n$ satisfies $(-\Delta+m^2)^n v=0$ outside a fixed ball. For
$G_1$ any of the six exterior coordinate half-spaces beyond the ball, solve
$(-\Delta+m^2)V=v$ there with zero Dirichlet trace and finite energy. Then
\[
 \|V\|_{H^1(G_1)}\le C\|e^{-ikr}v\|_{\dot H^{-1}},\qquad
                (-\Delta+m^2)^{n+1}V=0\text{ in }G_1.
\]
Indeed the modulated zero extension of any half-space $H^1_0$ test has gradient norm controlled by its $H^1$ norm. The same argument works with the opposite modulation.

For $t$ the inward distance from the planar boundary into $G_1$, and $T>0$,
\[
       \|V\|_{H^1(t>T)}\le C\exp(C_1 n-c_1 T)
                             \|e^{-ikr}v\|_{\dot H^{-1}}.             \tag{4}
\]
Fourier transform along the plane. Each $L^2$ half-line fiber is $\exp(-\lambda t)$ times a polynomial of degree at most $n$ where $\lambda=\sqrt{m^2+|\xi|^2}$. This follows by the scalar constant-coefficient equation in distributions for almost every frequency (test a countable dense set in the normal variable), excluding the growing solutions by square integrability. Each first derivative has the same description. In $x=2\lambda t$, expand the polynomial in the orthonormal Laguerre polynomials $L_j(x)=\sum_{l=0}^j\binom jl(-x)^l/l!$ for weight $e^{-x}$ (orthonormality follows by integrating their Rodrigues formula by parts). For weight $e^{-x/2}$ their norms are at most $\sqrt2\,5^j$ by the triangle inequality and $\sqrt{(2l)!}/l!\le 2^l$. This bounds the tail for weight $e^{-x}$ by Cauchy-Schwarz and an extra squared-norm factor $e^{-\lambda T}$. Integrate the fiber inequalities to get (4).

Take a radial cutoff $\chi_n=1$ up to radius $Ln$, zero past $2Ln$, with $L$ fixed sufficiently large. For any $f$ with uniformly bounded values and first derivatives the estimate implies
\[
  |\langle v,(1-\chi_n)f\rangle|
     \le C e^{-c n}\|f\|_{W^{1,\infty}}\|e^{-ikr}v\|_{\dot H^{-1}}.      \tag{5}
\]
Indeed partition the remote end by six smooth angular cutoffs on which a signed coordinate is at least $r/2$, and subdivide into dyadic annuli. Use (4) and the weak equation on each compactly supported test. The annular $H^1$ costs grow at most as radius to the power $3/2$ and the estimate sums for sufficiently large $L$. The remaining compactly supported piece $\chi_n p$ has finite modulated energy, proving finiteness. By (5) a discarded remote tail can be repaired in (3) exactly at square-root energy cost at most the right hand coefficient of the dual norm, by the same Hilbert duality.

## The one-sided lower bound

Take any sequence for (3) with $E(g_n)\le Cn$ and no mass bound. The map $\Gamma R(a)(p+g_n)$ vanishes at $m$ to order at least $n$. Indeed the Taylor series in $a^2-m^2$ gives exactly (3) by the resolvent identity, valid also by duality on these weighted inputs since the paired real-mass kernels and their fixed derivatives decay exponentially. Thus all shell tests of $D_a(p+g_n)$ of N229 vanish there to the same order. This follows by solving the homogeneous equation on the shell with that trace and zero on $\Gamma_A$, holomorphically near $m$.

Write $a_*=-ik$, $x=\Re a>0$. For fixed $h_0\in C^\infty_c(\Omega)$ use
\[
 F_n(a)=(a^2+k^2)\langle h_0,D_a(p+g_n)\rangle,\qquad
 b_n=\langle h_0,\Pi[(p+g_n)|_\Omega]\rangle
\]
with $\Pi$ the complete shell Dirichlet projection at $k^2$. These pairings are analytic in $x>0$. We claim the bounds
\[
 \begin{split}
 |F_n(a)+b_n|&\le C(1+n|a-a_*|)\quad
                   \text{near }a_*,\ \ x\ge1/n,\\
 |F_n(a)|&\le C(1+|b_n|)|1+n(a-a_*)|^{10}\quad (x\ge1/n).
 \end{split}                                                        \tag{6}
\]
For the second estimate away from a fixed small disk about $a_*$, the spectral theorem gives $\|R(a)\|\le x^{-2}$, $\|\nabla R(a)\|\le1/(2x)$ by the scalar bounds. The first spatial moments of the resolvent applied to $h_0$ are bounded by $C(x^{-2}+x^{-3})$, commuting the coordinates through the equation with Dirichlet trace. For fixed $a$ the moments exist by the free compact-source representation in the remote region. This and Hardy control the unsplit pairing with $g_n$. The split term is local on the shell. For the plane use the compact boundary lift and plane formula of N229. These bounds more than suffice for the power in (6).

Locally the shell pole contributes $-b_n$ and the regular part pairs against local mass $O(\sqrt n)$ before multiplication by $a^2+k^2$. The nonsplit plane term is bounded after multiplication. For the nonsplit correction write
\[
 W_n(r,\theta)=r e^{-ikr}g_n(r\theta),\qquad
 \|\partial_r W_n\|_{L^2(dr\,d\theta)}\le\sqrt{E(g_n)},\qquad
 \|W_n/r\|_{L^2(dr\,d\theta)}\le 2\sqrt{E(g_n)}.
\]
The first bound is the radial integration by parts identity, first on compact smooth demodulated inputs and then by density. The radial trace of $W_n$ at zero is zero. For the exterior resolvent pairing outside a fixed radius $r_1$ the kernel after extracting $e^{-ar}/r$ has the expansion
\[
 C(a,\theta)+O(1/r),\qquad
 C(a_*,\theta)=\frac1{4\pi}\langle h_0,U_A^{+,\delta_{-\theta}}\rangle .
\]
The $r$-derivative of the error is $O(1/r^2)$, uniformly up to the boundary of the half-plane near $a_*$. This is the compact-source Green expansion and outgoing local continuation used in 76-DR546. Explicitly expand $e^{-a|r\theta-y|}/(4\pi|r\theta-y|)$ for bounded $y$, including the compact boundary traces needed for the Dirichlet correction. In the correction pairing the leading integral in radius is
\[
 \int_{r_1}^\infty e^{-(a-ik)r}W_n\,dr
    =\frac1{a-ik}\int_0^\infty e^{-(a-ik)r}\partial_r W_n\,dr
         +O_{L^2_\theta}(\sqrt n).
\]
The denominator stays away from zero. The $O(1/r)$ kernel remainder integrated against $W_n$ costs $O_{L^2_\theta}(\sqrt n)$ as well: integrate by parts once against the exponential and apply the two preceding bounds with the extra $1/r$ in $L^2(r_1,\infty)$, retaining the trace at $r_1$ by the local bound. Thus the full correction before multiplication is $O(\sqrt{n/x}+\sqrt n)$, giving (6). No similar small-boundary estimate on the opposite sign is being asserted.

Divide $F_n$ by $(1+n(a-a_*))^{10}$ and the $n$-th power of
\[
             \beta_n(a)=\frac{a-m}{a+m-2/n}.
\]
For large $n$ the zeros are removable, and the maximum bound of (6) on $x=1/n$ is preserved inside that half-plane by the maximum principle. At $a=a_*+z/n$ for fixed $z\ge2$ the modulus of the power tends to $\exp(-\gamma_m(z-1))$, $\gamma_m=2m/(m^2+k^2)$. As in N229 take one large $z$ to absorb the $|b_n|$ term and obtain bounded shell projections using finitely many tests. Then
\[
    \limsup_n |F_n(a_*+z/n)|\le C(1+z)^{10}e^{-\gamma_m z}.
\]

Pass to a weak limit $a_-(t,\theta)$ in $L^2(dt\,d\theta)$ of
\[
       \left. e^{2ikr}\partial_r W_n(r,\theta)/(-2ik)\right|_{r=nt}.
\]
The shell projections may be taken convergent to $\phi$. In the leading integral above $a-ik\to-2ik$, so multiplication by $a^2+k^2$ and the change of radial variable give the limiting correction pairing
\[
    -\frac{ik z}{2\pi}\int_0^\infty e^{-zt}
       \int_{S^2}\langle h_0,U_A^{+,\delta_{-\theta}}\rangle
                               a_-(t,\theta)\,d\theta\,dt .
\]
All $O(\sqrt n)$ errors disappear. The plane contributes the actual unit total on the shell. The one-sign support argument of 76-DR546 therefore gives
\[
      U_A^{+,\delta_d+\eta_t}|_\Omega=\phi,\qquad
      \eta_t(\theta)=-ik\,a_-(t,-\theta)/(2\pi)
                              \quad\text{a.e. }0<t<\gamma_m .
\]
Indeed the Laplace transform, divided by the leading $z$, of the test discrepancy is polynomially bounded times $e^{-\gamma_m z}$ for every $z\ge2$. Push $e^{-t}$ times the discrepancy to $s=e^{-t}$ and use its moments at the positive integers. Their Laurent series continues the Cauchy transform across $(e^{-\gamma_m},1)$, so the measure vanishes there by the Poisson boundary differences. Take a countable dense family of shell tests. Since the total continues in $G$, uniqueness and the impossibility of an entire nonzero outgoing solution fix a single $\eta_t=\eta$ throughout this interval up to null sets. The zero outer shell trace gives an exact match, with this density. Hence
\[
 \liminf E(g_n)/n\ge4k^2\int_0^{\gamma_m}\|a_-(t,\cdot)\|^2dt
          =16\pi^2\gamma_m\|\eta\|^2
\]
on the lower-limit subsequence. In particular the empty case gives divergence of $K_n/n$.

## Upper bound and the bounded branch

For an exact match with correction $\eta$ extend its total by zero through $A$ and subtract the original plane to form $s$. Since $R(a)(p+s)=(p+s)/(k^2+a^2)$ on $G$ for positive real $a$, it satisfies all the moments, without an energy assertion. First suppose the remote part of $s$ is a fixed compact-source combination of incoming and outgoing kernels and their derivatives as in N229. Use the radial construction of N229 with
\[
          I_n(a)=\big((m-a)/(m+a)\big)^n.
\]
The compact-source tail subtracted there has free Yukawa potential vanishing to order $n$ at $m$ near both walls by the spherical average formula. The correction for $\Gamma_A$ preserves that order, so (3) holds exactly. Formula (2) of N229 applies with $R=n,\gamma=\gamma_m$ by the same Fourier proof. Apply it also to one more derivative to see that in the remote region **each Cartesian derivative separately** of the retained field equals that derivative of $s$ times the radial indicator up to $o_{L^2(dx)}(\sqrt n)$. There is no differentiation of a discontinuous indicator. Thus in the energy gradient the outgoing leading part cancels, while the incoming coefficient $A_-$ contributes $4k^2\gamma_m n\|A_-\|^2+o(n)$. On the fixed interior ball the field is unchanged with finite local energy, including through $A$ where the total has continuous zero trace.

For general $\eta$ keep its actual scattered field and approximate just the Herglotz correction by fixed finite spherical sums as in N229. For the remainder $f$ of angular norm $\epsilon$ (meaning the Herglotz wave of a density of that norm), use $\chi_n f$ plus the exact repair in (5). Its energy square root is at most $C\sqrt n\,\epsilon$ by the scaled bump Schur estimate of N229 on the wave and first derivatives and the uniform $W^{1,\infty}$ bound. Passing first in $n$ and then in $\epsilon$ proves the reverse inequality in (1), with the physical factor $\|A_-\|^2=4\pi^2\|\eta\|^2/k^2$.

If the limit is zero, closedness of the affine set gives a pure match. For such a match $s$ itself has finite energy, because its free end after demodulation is $O(r^{-1})$ with gradient $O(r^{-2})$. Its extension through $A$ affects no tests, so the harmonic lift in (2) gives an upper bound for all $K_n$. Weak compactness gives a finite-energy solution of all the moments attaining their limiting cost.

To prove equality, any finite-energy difference $v$ solving the homogeneous moments has $\Gamma R(a)v=0$ throughout $\Re a>0$ by analytic continuation. Its restriction under the resolvent on $\Omega$ is thus the Dirichlet resolvent on $v|_\Omega$. At $a\to-i\kappa$ from the right for **each** positive shell eigenfrequency $\kappa$, the unsplit compact pairing multiplied by $a^2+\kappa^2$ tends to zero. This follows by the same integration by parts as (6) with fixed energy, giving $O(x^{-1/2}+1)$ before multiplication because $a-ik\to-i(\kappa+k)\ne0$. The split side extracts the entire corresponding eigenspace. Completeness gives $v|_\Omega=0$ and hence $R(a)v|_\Omega=0$ for all positive $a$.

For clarity, this forces $v=0$ in $G$ even without global finite mass. The heat operators $e^{-tH}$ on tests are dominated in modulus by convolution against the free heat kernel by the Dirichlet maximum principle, first on real phase projections and then taking the supremum. They pair against $v$ continuously for $t>0$ with at most polynomial growth, by $\|v/r\|_2<\infty$ and the weighted $L^2$ bound on free heat convolutions. Thus the resolvent Laplace formula, first for truncated data then by the same bound, and uniqueness of Laplace transform give $e^{-tH}v=0$ on $\Omega$ for every $t>0$. At fixed positive time the heat solution is real analytic in space in the connected exterior. Locally one can multiply by a compact cutoff equal to one near a test ball and evolve from time $t/2$ by the free heat formula. The forcing on the spatial cutoff derivatives is separated from the smaller ball, so the real Gaussian decay near zero elapsed time dominates also for small complex spatial shifts. Local smoothness follows from the heat equation, or by placing distributional cutoff derivatives on the separated kernels. This proves the asserted analyticity. Hence it vanishes throughout $G$ and passage to time zero in distributions gives $v=0$. The unique exterior solution of the moments now fixes the minimizing harmonic extension by the ordinary energy principle. This proves (2).

## Scope

The subspaces of tests include all azimuths, or one can average around the axis if the center is on it and the pair is coaxial. The powers are finite in number at each step, the test densities on the full outer wall are not truncated. The estimates retain the three-dimensional radial Jacobian and make no use of any meridian regularity limit. The one-direction phase was used twice, in selecting just one resolvent sign without any mass bound and in the bounded energy of the pure scattered tail. The mixed example R998 cannot have bounded or sublinear $K_n$, even when one allows arbitrary $L^2$ corrections in (1), since closedness and zero distance would imply an actual pure match. The remaining general task is to exhibit unbounded ratios for the true $\mathcal V_n$ for all pairs, or an exact physical bounded example. Neither follows from this cost law.
