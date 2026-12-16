# N90. A scalar holomorphic test on the full signed exterior, including the two-hole case

This test concerns the actual continuation along the complex axis. It is distinct from the meridian continuation with the two endpoints moving separately. Let the signed section in the complex *height* plane be $K=\{z+i\rho:(\rho,z)\in\overline D_{\rm signed}\}$ for a smooth legal axial obstacle $D$. Write $E=\mathbb C\setminus K$. Normalize coordinates with $p=e^{ikz}$.

On the real positive axis end and the real negative axis end take the two traces of the **total minus the fixed plane** and continue them in the complex height $\xi$. Allow an additional smooth axial illumination $Hh$ for a countertest. Call its entire axis trace $l(\xi)$. For the original problem $l=0$. The two traces $v_1,v_2$ are defined near infinity by the two continued germs, not by equating the germs on the two real ends.

### The invariant product and a pure-end selection

On $E$ the two germs have well-defined continuation as an unordered pair. Their product $Z=v_1v_2$ is holomorphic on $E$ and smooth to the edge. For the original problem it is $O(|\xi|^{-2})$ at infinity. More precisely in the class with smooth additional illumination,
\[
 \int_{E}|Z'|^2\,dA <\infty
\]
holds exactly if the total minus $p$ is purely outgoing **or** purely incoming. The two possibilities are distinguished for a nonzero remainder by the sign of its spherical current. No hypothesis on the location of the angular support of a correction enters this result.

To prove it, put $s$ equal to the outgoing part for the full illumination. Represent $s$ by a smooth compact rotational volume density in $\overline D$ flat at the wall, by smooth extension as in N86. On the axis each source term uses one sign of
\[
      \delta^2=(\xi-z_s-i\rho_s)(\xi-z_s+i\rho_s).
\]
Start with $\delta=\xi-z_s+O(1/\xi)$ at infinity. The traces for $s$ are $g_1,g_2$ from the kernels $e^{ik\delta}/(4\pi\delta)$ and $-e^{-ik\delta}/(4\pi\delta)$ respectively. This is the correct choice because the first is the physical kernel on the upper axis and the second on the lower one. A loop in $E$ winds with constant integer index on each connected component of $K$. For a signed disk no sign changes. For two disks the sign change is the parity of the sum of these two indices, the same for every source. Thus an interchange of the germs creates no ambiguity in $Z$. No assertion about the action on arbitrary two-coordinate determinations for a torus is needed. Smooth boundary limits follow as in N86 from the two distance factors and flat density, with local branches. The formulas hold also for a compact wall measure away from the projections of its support.

Near infinity $g_1=e^{ik\xi}G_1(1/\xi)$ and $g_2=e^{-ik\xi}G_2(1/\xi)$ with $G_i$ holomorphic and vanishing at zero, by uniform kernel expansion over the compact support. Their sum $J=g_1+g_2$ is entire by the sine quotient and is the trace of an entire regular axial wave, written $J_{\rm sp}$ below. Both $J$ and $l$ are $O(1/|\xi|)$ on the real ends by the expansions and elementary oscillatory integration on the angular interval. Hence
\[
            Z=g_1g_2+l(J+l).
\]
The first term is holomorphic outside $K$ and decays quadratically. The second is entire. A finite exterior Dirichlet integral makes the derivative of this entire term square integrable on the whole plane, hence zero by the mean value estimate on expanding disks. Real-end decay then gives $l=0$ or $l=-J$ identically.

A regular axial Helmholtz solution is fixed by its real axis trace by the even power series recurrence at the axis and unique continuation. Thus the first option means $Hh=0$ and hence $h=0$ by Fourier injectivity. The second means $Hh=-J_{\rm sp}$, so the residual $s-J_{\rm sp}$ has the incoming kernel $e^{-ik|X-Y|}/(4\pi|X-Y|)$ with the original volume density. Conversely a purely incoming residual gives this second option by equality of the two entire corrections, since their difference would be an entire incoming solution. The outgoing converse is the same. The flux $\int_{|X|=R}\Im(\bar v\partial_Rv)\,dS$ for the physical residual $v=U-p$ is strictly positive in the outgoing case and strictly negative in the incoming case by radiation and Rellich, since the wall value $-p$ excludes a zero residual. In particular the actual R998 mixed correction has both nonzero branches on some open angular sets and fails the finite integral test. Its incoming part is nonzero on the antipodal belt, and outside the forward belt the outgoing part includes the scattered pattern without any correction. This pattern is analytic and not identically zero in R998.

### What can be computed on the physical wall

For a disk meeting the axis, parametrize the upper signed arc by arclength $\gamma(t)=z(t)+i\rho(t)$ from the north to the south pole, $0<t<L$, and put $q=\partial_\nu U$ for the full wave. Write $\delta_s$ for the holomorphic interior root of $(\xi-\gamma(s))(\xi-\overline{\gamma(s)})$ positive on the interior real segment. For $\xi=\gamma(t)$ the actual total germs are
\[
 p+v_1=\int_0^t \rho(s)q(s)\frac{\cos(k\delta_s(\xi))}{\delta_s(\xi)}\,ds,\qquad
 p+v_2=\int_t^L \rho(s)q(s)\frac{\cos(k\delta_s(\xi))}{\delta_s(\xi)}\,ds .
\]
At $\xi=\overline{\gamma(t)}$ use the conjugated kernel with the same $q$. Indeed the zero-extension representation gives the entire incident trace $p+l=\frac12\int_0^L\rho q e^{ik\delta_s}/\delta_s\,ds$ on the interior real segment and hence throughout the interior. The exterior root normalized at infinity agrees with the interior root at the north pole for each fixed interior source label, and is opposite at the south pole. The quotient of the boundary roots is continuous and takes only the values $\pm1$ on each side of the source. Taking the difference of the interior and exterior integrals gives the formulas. Normal approach is justified by a uniform bound $C_t|s-t|^{-1/2}$ locally at the source and compact domination elsewhere. In the two-disk case the argument using the real interior interval is unavailable, and one keeps the explicit $p+l$ and both exterior layers. In particular, taking only the product of the two scattered layer traces would test the outgoing condition relative to an unknown full incidence. It would pass the mixed counterexamples too.

### A strict sign under nesting

For pure illumination, $Z$ and also $I=v_1v_1^\#+v_2v_2^\#$ with $f^\#(\xi)=\overline{f(\bar\xi)}$ are single valued. For $I$ the simultaneous permutations follow by reflecting each path from a real base point near infinity. Both decay quadratically. For $I$ the leading coefficient is $(|F(d)|^2+|F(-d)|^2)/(16\pi^2)$ in the stated far-field normalization. Neither function is constant. Each germ is nontrivial by real-axis recurrence applied separately on an exterior end and the nonzero boundary value of the residual. On the exterior real ends $I$ is the sum of their squared moduli. At a pole on a disk wall this sum is at least one. For either function $H$, put
\[
     A_D(H)=\tfrac12\Im\oint_{\partial K}\overline H\,dH
\]
with the material on the left. For the two-disk geometry the two contributions for $I$ are equal by reflection. Stokes' formula and holomorphicity give
\[
 A_D(H)=-\int_E|H'|^2\,dA<0 .
\]
In a true strict match the germs agree by continuation from their physical ends on the common exterior. Thus
\[
       A_B(H)-A_A(H)=\int_{K_B\setminus K_A}|H'_A|^2\,dA>0.
\]
This includes a change from two disks to one. The strict inequalities require no choice of a cut. They give no contrary ordering from the shell eigenspace. In particular exterior holomorphicity by itself permits exactly this ordering on arbitrary nested contours.
