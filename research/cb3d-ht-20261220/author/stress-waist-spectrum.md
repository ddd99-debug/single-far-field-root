# The shrinking waist, the odd radial threshold and exclusion at equality

This is an informal stress test and supplementary author argument for the native record B-ring3 and [waist.md](waist.md). I read the draft with SHA-256 `aa1e76cd0b53982ce6274281b4a2a231ab09e01f7a8c7a06d114ca81a36a5275`. No independent verification has been requested by the tester. The notation is that of the one unit plane at $k=1$, $d=e_3$, and $R$ the half-turn about the incidence axis. Only the smooth radial geometry with fixed positive core and the full physical complex field is considered.

**Findings.** The real spectral cluster and absolute-value arguments work with the stated paired-cone lower bound. The inequality does not require simplicity of the cut ground state. There must be at least two levels **strictly below** one by a uniform gap in the uncut room, as well as at least four levels tending to one there. In the upper odd half-ball the third radial-angular level is $z_{4,1}^2/b^2$ with $8.1825<z_{4,1}<8.1826$. On a half-shell its exact counterpart is the first degree-four level. The additional argument in §§4–6 below excludes even saturation of the shell threshold $b_4(a)$ along a matching sequence. The two halves must both be used in that argument.

## 1. The two physical quasimodes, then the full finite cluster

Use the star-shaped bound and the paired-cone assertion (67) of waist.md. In particular the lower bound applies to **each unit real combination** of the two quadratures, with a constant depending on the chosen cone but independent of the member. The point is stronger than a lower bound on the total modulus. For the measure argument yielding (67), it matters that the representation by the two conormals uses the rotation to replicate the small real projection on both halves of the outer boundary. The real part of the outgoing kernel contains the singular $\cos r/r$ contribution only from the limit of this real projection. The other projected measure enters with the entire kernel $\sin r/r$, so continuation to the exterior along the empty cone of the first measure is valid. No equality is needed in an enclosed common fluid, which is absent for the radial graph geometry.

Here is an alternative check on the cutoff step. Write $u$ for any one real combination with coefficients of Euclidean norm one, zero-extended from $Q$. It solves the homogeneous chamber equation with zero trace. The uniform $L^2$ bound implies a uniform $L^\infty$ bound, for instance by comparison of $u=2(-\Delta_Q+1)^{-1}u$ with the positive whole-space resolvent of $2|u|$. Its kernel $e^{-|x|}/(4\pi |x|)$ has finite $L^2$ norm. For the capacitary cutoff $\chi$ described in waist.md write $\zeta=1-\chi$. The exact energy identity on $Q$ is
\[
       \|\nabla(\zeta u)\|_2^2
         =\|\zeta u\|_2^2+\|u\nabla\zeta\|_2^2 .
\]
It follows by testing with $\zeta^2u$. Thus $\|\zeta u\|_{H^1(Q)}=o(1)$ without a uniform estimate on the shape of the room. For $D=Q\cap\{z>0\}$ the function $v=(\chi u)|_D$ is in $H^1_0(D)$; compact interior approximation of $u$ works because each compact support after multiplication misses the equatorial crossing inside $Q$. For tests in $H^1_0(D)$ extended by zero to $Q$ one obtains the residual $(-\Delta_D-1)v=o(1)$ in the energy dual simply by subtracting the small error $\zeta u$ on $D$. For the uncut problem the same upper cutoff extended by zero has the dual-resolvent bound in (70): test against $\varphi=(-\Delta_Q+1)^{-1}f$ and use the equation of $u$ with test $\chi_+\varphi$. Both $\|\varphi\|_\infty$ and its energy norm are bounded by $C\|f\|_2$ by the same comparison. The residual pairing is bounded by $C\|\nabla\chi\|_2\|f\|_2$. The cutoff multiplication on $Q$ has no jump inside $Q$, and extensions to the other half are unnecessary in this test.

The two real combinations on a fixed half have a Gram matrix bounded below by a positive constant, since a fixed pair of cones can be chosen strictly inside the half. The same argument on the other half and disjointness between cutoffs supply a four-dimensional family in $Q$. For an interval around one, the $L^2$ multipliers of the resolvent residual are bounded away from zero off that interval. If the spectral subspace inside had dimension below the dimension of the selected family, a unit coefficient vector would give a combination orthogonal to it, contradicting the norm lower bound. This also explains why a mere bound on the Rayleigh quotient would be inadequate if there are other levels below one.

If $\lambda_1(D_j)\to1$ along a subsequence, take **all** levels tending to one along a further subsequence. A common ball bounds the number of levels below two by Dirichlet comparison. Consequently this cluster is an initial block of some fixed finite length $p\ge2$ and there is a uniform positive gap above it. The real orthonormal basis vectors converge after extraction in $L^2$ under zero extension, by their uniform energy. For any fixed real combination $f_j$ of the block, $|f_j|$ has the same mass and Dirichlet energy, so the gap places $|f_j|$ within $o(1)$ in mass norm of the block. The limit space is therefore closed under absolute values. The argument remains valid for disconnected cuts. In particular it would be inappropriate to take just a selected pair in a larger cluster and assert this closure for the pair.

One can check the nonnegative disjoint basis directly. For a basis $v_i$ set $H=\sum_i|v_i|$. If a ratio $v_i/H$ has infinitely many essential values on $\{H>0\}$, choose arbitrarily many disjoint ordered intervals of essential values separated by thresholds. The functions $(v_i-tH)_+$ for these thresholds lie in the space and can be made successively independent by testing on the intervening positive-measure sets. This contradicts finite dimension. Each ratio has finite essential range, and a joint-value indicator multiplied by $H$ is obtained with
\[
                \left(H-M\sum_i |v_i-c_iH|\right)_+
\]
for sufficiently large $M$, with $c_i$ the desired joint values. The nonzero such functions form the required basis. Importantly no assertion of convergence in energy of the original cluster is required for this step.

## 2. Stress test of the ray argument and the resulting count

For two of those disjoint nonnegative limits $F,G$, nonnegative approximations $f_j,g_j$ are absolute values of block combinations. The form shifted by the lowest level is nonnegative, and its Cauchy–Schwarz inequality makes their residuals small in $H^{-1}(D_j)$. The truncation test $\varphi\min(f_j/\epsilon,1)$ for $\varphi\ge0$ smooth compactly supported gives $-\Delta F\le F$ on space, because the term differentiating the truncation is nonnegative. First take $j\to\infty$ with $\epsilon$ fixed, using strong $L^2$ convergence of the multipliers and weak convergence of gradients, then let $\epsilon\to0$. This does not assert a homogeneous limit equation across varying internal boundaries.

The only potential way for two disjoint limits to contribute on the same ray is at disjoint radial intervals. On a positive-measure collection of such directions choose four strictly ordered compact rational intervals in $(a,b)$ as in §4 of waist.md. The first two carry $F$ and the last two $G$, after relabeling. One-dimensional almost-everywhere continuity is enough. The product of a smooth intermediate radial cutoff and the clipped minimum of the first and last interval mass norms really is an admissible zero-trace test factor. For compactly supported approximants the closure of its angular support consists of directions whose rays meet both compact end supports, by subsequential compactness. The single-interval property places the entire intervening **closed** support inside $D_j$. Passing to the test factor at fixed $j$ uses bounded energy and mass convergence. Its squared quotient by $f_j+\epsilon$ is then admissible for each fixed $\epsilon>0$, with a bound depending on $\epsilon$ but independent of $j$. The logarithmic estimate and the divergence on the middle radial segment consequently exclude this co-occurrence. The other possibility of co-occurrence on opposite rays is excluded already by the pointwise ordering of each radial pair, followed by strong radial-norm convergence in angular $L^2$.

The final local argument needs a full circle of good directions rather than a single ray. The positive angular mass of one basis element has $H^1$ regularity in the two angular coordinates, by the norm inequality for the radial $L^2$ integral. Rescaling a small annulus about a positive Lebesgue point gives vanishing squared deviation and vanishing two-dimensional Dirichlet energy. Integrating on the circles of the annulus gives a positive-measure family of good radii with uniform positivity by the one-dimensional embedding. One can choose such a radius where the other finitely many trace restrictions also hold. All other nonnegative limits vanish on the corresponding lateral boundary, and every basis element vanishes on the rotated lateral boundary. Testing their global subsolution inequalities on the truncated narrow cones is legitimate by zero trace and nonnegative approximation. The angular Poincaré constant times $b^2$ tends to zero. Hence the claimed vanishings hold inside the cones, which contradicts the two real phase lower bound for that cone pair. This use of $H^1$ in angular dimension two and of the single radial interval is essential. Interior positivity of an arbitrary weak limit in a moving room would not give the same conclusion.

It follows that on both halves $\limsup\lambda_1<1$, and the two nearby levels force $\limsup\lambda_3\le1$. Additionally, extending the two half-ground-states by zero to the full room gives a two-dimensional form subspace bounded strictly below one, since their gradients also have disjoint supports almost everywhere. Together with the four quasimodes this gives
\[
           \limsup\lambda_2(Q_j)<1,\qquad
           \limsup\lambda_6(Q_j)\le1 .
\]
These conclusions concern ordered levels with multiplicity. They do not require the two chambers to have a shared limiting open set.

## 3. Which odd eigenvalue is third?

Put $H_{a,b}=\{a<r<b,\ z>0\}$. Extend a real $v\in H_0^1(Q^+)$ by zero and set
\[
           E v=2^{-1/2}(v-v\circ R).
\]
The two terms have disjoint nonzero sets almost everywhere and likewise disjoint nonzero gradient sets, since each Sobolev gradient vanishes almost everywhere on its zero level. This map preserves both mass and energy into the $R$-odd sector of $H^1_0(H_{a,b})$. Odd reflection in the equator, with the usual factor $2^{-1/2}$ if comparing masses, gives harmonics with azimuthal order $m$ odd and $\ell-|m|$ odd. Thus degrees are even, starting at two. Degree two admits exactly two real angular modes $m=\pm1$ and degree four admits four $m=\pm1,\pm3$.

The radial variable after multiplication by $r$ has operator $-d^2/dr^2+\ell(\ell+1)/r^2$. For the same radial index the levels increase strictly with $\ell$ by the variational principle. To order the first degree-four level against the second degree-two level, at energy one take $u_2(a)=0,\ u_2'(a)=1$ for $a>0$. The function
\[
          v=(d/dr-4/r)(d/dr-3/r)u_2
\]
solves the degree-four equation by differentiation. At every zero of $u_2$ one has $v=-7u_2'/r$, which alternates sign at $a$ and the next two zeros. Thus $v$ has at least two zeros strictly between $a$ and that second subsequent zero. Its Wronskian with the degree-four solution $u_4$ initialized by $u_4(a)=0,\ u_4'(a)=1$ is nonzero at $a$. Separation of zeros gives a zero of $u_4$ between consecutive zeros of $v$. When $a=0$, take $u_2=rj_2(r)$. The raised solution is regular in degree four and has a sign change between the first two positive zeros of $u_2$. In either case scaling the interval by the square root of its degree-two second eigenvalue yields the strict comparison on any interval. Consequently the third through sixth odd levels all equal the first degree-four level. Denote the first unit-energy degree-four zero beyond $a$ by $b_4(a)$, using the regular solution at $a=0$. The third level is strictly larger than one for $b<b_4(a)$, equal at that threshold. Strict increase of the first radial eigenvalue on removing the initial interval yields $b_4(a)>b_4(0)$ for $a>0$.

For a numerical check entirely by rational bounds set
\[
 H(x)=x^5j_4(x)=(x^4-45x^2+105)\sin x+(10x^3-105x)\cos x .
\]
The regular $u=xj_4(x)$ increases and stays positive up to $\sqrt{20}$ by $u''=(20/x^2-1)u$. Variation of constants for $u''+u=20u/x^2$ from that point keeps it positive through a further $\pi/2$. Consecutive positive zeros have gap strictly above $\pi$ by the Dirichlet interval Poincaré inequality and the strictly positive potential. Hence the second zero is above $9$. For reproducibility the following Python inequalities use degree 54 Taylor polynomials with the Lagrange remainder.

```python
from fractions import Fraction as F
from math import factorial as fac
for x,lo,hi in [(F(81825,10000),253,254),(F(81826,10000),-159,-158)]:
    S = sum((-1)**n*x**(2*n+1)/fac(2*n+1) for n in range(27))
    C = sum((-1)**n*x**(2*n)/fac(2*n) for n in range(28))
    A,B = x**4-45*x**2+105,10*x**3-105*x
    H,D = A*S+B*C,(abs(A)+abs(B))*x**55/fac(55)
    assert F(lo,1000) < H-D and H+D < F(hi,1000)
```

It follows that $8.1825<b_4(0)<8.1826$, in particular the third odd half-ball level exceeds one at radius eight. The comparison for $Q^-$ is identical because $R$ preserves the lower half.

## 4. Excluding threshold saturation by the actual exterior fields

Here is a strengthening within the same hypotheses, using the uniform physical estimates in waist.md, including the paired cones. For **fixed** $a>0$ and fixed compact zero-capacity waist set $K$, there exist $\eta,\delta_0>0$ such that no distinct matching pair in that statement can have
\[
      a\le r_A(\omega)\le b_4(a)+\eta,\qquad
      Q\cap\{z=0\}\subset\{x:\operatorname{dist}(x,K)<\delta_0\}.
\]
No numerical size of $\eta,\delta_0$ is claimed. If this failed, write $b=b_4(a)$ and take a sequence with $\eta,\delta_0$ replaced by $1/j$. All previous bounds apply using the common enclosing radius $b+1$.

Take three real orthonormal eigenfunctions at the first three levels of $Q_j^+$, whose levels are at most $1+o(1)$ by §§1–2. Select a real unit linear combination $v_j$ whose odd extension $f_j=Ev_j$ is orthogonal to the first two odd eigenfunctions of the **fixed** half-shell $H_{a,b}$. All functions are zero-extended to a common larger ball for this selection. By compactness $f_j$ converges after extraction weakly in $H^1$ and strongly in $L^2$ to $f$. It vanishes outside the closed half-shell and so lies in $H^1_0(H_{a,b})$ by the Lipschitz trace theorem. It is odd, has unit norm, is orthogonal to the first two odd modes and has energy at most one. Equality follows from §3. In particular the convergence is strong in $H^1$, and
\[
     f=F_4(r)Y_4(\omega)
\]
where $F_4>0$ on $(a,b)$ is the first radial factor and $Y_4$ is a nonzero real degree-four harmonic. It is nonzero almost everywhere in the half-shell. Repeat on the lower half on a common subsequence.

Both odd extensions vanish off $Q_j\cup RQ_j$. Their mass convergence and the almost-everywhere nonvanishing imply
\[
       |\{a<r<b\}\setminus(Q_j\cup RQ_j)|\longrightarrow0.
\]
Indeed the integral of the squared limiting mode on the missing subset of each half tends to zero. Split this subset according as the limiting squared mode is above or below a small positive threshold. Since $O_j=A_j\cup RA_j$ contains the core and both differences, $|B_b\setminus O_j|\to0$ for $B_b=\{r<b\}$. An upper-half argument alone would not yield this conclusion.

## 5. Recovering a channel of the physical exterior without shape convergence

Return to the upper half and write $u_j=v_j/\sqrt{2}$, so $f_j=u_j-u_j\circ R$. Pass to weak $H^1$ and strong $L^2$ limits $u_j\to u$. As $u_j$ and $u_j\circ R$ have disjoint nonzero sets, strong mass convergence gives the same property of $u$ and $u\circ R$. Once again their gradients are disjoint almost everywhere. Thus
\[
 \|u_j\|_{H^1}^2=\tfrac12\|f_j\|_{H^1}^2
           \longrightarrow \tfrac12\|f\|_{H^1}^2=\|u\|_{H^1}^2 .
\]
In particular $u_j\to u$ strongly in energy. Choose a small open connected angular disk $P$ with closure in the upper hemisphere where $Y_4$ has no zeros. On $(a,b)\times P$ the ratio $u/f$ belongs locally to $H^1$ and takes only the values zero and one. Its gradient vanishes almost everywhere, so it is constant. Replacing the disk by its rotation by $R$ if necessary, we have $u=f$ throughout this product up to null sets.

For a smooth compactly supported test $\varphi$ in $\{r>a,\ \omega\in P\}$, choose a closed interval $I\Subset(a,b)$ of positive length **below** the smallest radius of its support. Put
\[
        h_j(\omega)=\frac{1}{|I|}\int_I \frac{u_j(r,\omega)}{f(r,\omega)}\,dr .
\]
Then $h_j\to1$ strongly in $H^1(P)$ by the energy convergence and the smooth bounded inverse of $f$ on $I\times\bar P$. Moreover $h_j=0$ almost everywhere on the open directions with $r_{A_j}>\max I$ because $u_j$ is supported in the closure of $Q_j^+$. Hence $h_j\varphi\to\varphi$ strongly in $H^1$, and each product has compact support inside the exterior of $A_j$. In fact its support lies where $r_{A_j}\le\max I<\min_{\operatorname{supp}\varphi}r$ by continuity of the radial graph. This gives positive separation for each fixed $j$, with no uniform lower bound on the Euclidean separation needed. Such products are admissible weak exterior tests.

Let $U_j$ be the physical total in the exterior of $A_j$ extended by zero, and $V_j$ the same total restricted to the exterior of $O_j$ and extended by zero. The restriction has zero trace on the entire envelope because the two exterior totals agree on the common exterior, which is connected here. The individual envelopes are Lipschitz radial graphs. Both sequences are bounded in $H^1_{\rm loc}(\mathbb R^3)$ by the star-shaped estimate for $A_j$ and the zero trace. Take weak $H^1_{\rm loc}$ and strong $L^2_{\rm loc}$ limits $U,V$. By §4, $V=0$ in $B_b$. For $r>b$ the limits agree and solve the homogeneous equation. Subtraction of $p=e^{iz}$ gives an outgoing field there, since on a larger fixed sphere the Cauchy traces converge by interior regularity, and the exterior outgoing representation passes to the limit. The zero trace at $b$ and exterior uniqueness now imply
\[
                U=V=U_{B_b}\qquad (r>b).
\]
Using the tests $h_j\varphi$ in the equation of $U_j$ shows $(\Delta+1)U=0$ in the whole cone $r>a,\ \omega\in P$. Also $U=0$ inside the fixed core $B_a$ and has zero trace on its sphere. The cone therefore gives a true continuation across $r=b$ with a zero trace at $r=a$. This argument would fail if the bounded-energy convergence of $u_j$ were only weak. The equality at the odd spectral threshold supplies the needed strong convergence.

## 6. Why no such continuation of the single plane exists

For completeness the exterior unit-plane total for a ball extends to a real analytic Helmholtz field for every $r>0$. To see this, let $c_{\ell m}$ denote the spherical harmonic coefficients of $p$ on $r=b$ in an orthonormal basis. Removing its Taylor polynomial of degree $\ell-1$ in $\cos\theta$ gives
\[
       |c_{\ell m}|\le C_b b^\ell/\ell! .
\]
The outgoing scattered coefficients are $-c_{\ell m}h_\ell^{(1)}(r)/h_\ell^{(1)}(b)$. The needed estimate follows directly from the outgoing radial solution
\[
 h_\ell^{(1)}(r)=\frac{(-i)^{\ell+1}e^{ir}}{r}
      \sum_{k=0}^{\ell}\frac{i^k(\ell+k)!}{k!(\ell-k)!(2r)^k},
\]
which is verified by substitution. The outgoing normalization and Wronskian with its conjugate prevent a positive real zero. After dividing by $-i e^{ir}(2\ell-1)!!\,r^{-\ell-1}$ the term $k=\ell-n$ becomes
\[
     \frac{(-2ir)^n}{n!}\prod_{s=0}^{n-1}\frac{\ell-s}{2\ell-s}.
\]
It is bounded by $r^n/n!$ and tends to $(-ir)^n/n!$. The normalized sum tends uniformly on compact positive radial intervals to $e^{-ir}$. Thus on every such interval the Hankel quotient is bounded by $C (b/r)^{\ell+1}$. The scattered series converges locally in mass away from the origin to a distributional solution, analytic by the constant coefficient equation. In the exterior it agrees with the physical scattered field, as required.

Unique continuation in the cone now identifies $U$ there with that continued ball total. Analyticity on the sphere $r=a>0$ turns its zero trace on $P$ into a zero on the full sphere. A Helmholtz field vanishing on both $r=a$ and $r=b$ has identically zero coefficients of every degree satisfying $\ell(\ell+1)>b^2$, by the radial energy identity on $(a,b)$ followed by the radial ODE. The total is therefore confined to finitely many angular modes even for $r>b$. Every fixed angular coefficient of the unit plane tends to zero as $r\to\infty$ by integration on the sphere and the Riemann–Lebesgue lemma. The scattered field is uniformly $O(1/r)$. A finite-mode total would tend to zero in angular mass, contradicting the constant angular norm $\sqrt{4\pi}$ of the incident plane.

This excludes the proposed sequence, proving §4 with non-effective positive slack. The first use of physical purity is in the paired-cone bound of waist.md. The last contradiction independently uses the prescribed entire plane and the genuine outgoing condition. A finite sum of regular standing modes can vanish on both spheres without contradicting that radial energy argument, so the final step cannot be replaced by a general claim about two zero surfaces. No conclusion follows here for arbitrary large radii, an absent waist, or radial cores tending to zero.
