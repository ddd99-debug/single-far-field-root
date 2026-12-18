# Lemma 5. Exact optical calibration with a shifted polynomial density

## statement

Use the nonsymmetric family from Lemma 4 on its whole final closed parameter interval, with the small nonzero $s$ fixed. Write $V_\beta$ for its real generating field. Fix $t_0$ so high above a common enclosing ball that the point $x_0=t_0d$ is exterior to all walls even after small perturbations, and take $kt_0\in2\pi\mathbb Z$. Put
\[
 K_\mu(x)=J_0(k\rho\sqrt{1-\mu^2})e^{ik\mu z},\qquad
 \mathcal J h(x)=-\frac{k}{2}\int_{-1}^1 K_\mu(x)h(\mu)\,d\mu .
\]
There are arbitrarily close perturbations on the enclosing ball of the generating fields, preserving the nodal walls up to arbitrarily small smooth deformation, of the form
\[
 v=\tau\cos(kz)+\mathcal J h,\quad \tau>0,\qquad
 h(\mu)=e^{-ikt_0\mu}P(\mu),\quad P(-\mu)=\overline{P(\mu)}\quad(\mu\in\mathbb R), \tag{7}
\]
where $P$ is a polynomial, and
\[
 h(1)=h(-1)>0,\qquad 2\tau\Re h(1)=k\int_{-1}^{1}|h|^2\,d\mu. \tag{8}
\]
The perturbed fields and walls can be chosen continuously in $\beta$. Closeness can be required in any fixed finite number of spatial derivatives.

## proof

Recall that $V_\beta$ has two nondegenerate zero saddles on the walls, from the two former equatorial crossings, and otherwise the wall zeros are regular. Begin with the family $V_\beta+y_1 F_A+y_2 F_B$, using the two even correcting fields of Lemma 4 and $y$ in a small closed ball about zero. Its two critical values have a uniformly invertible derivative in $y$ at zero, since this derivative was the identity before the small symmetry breaking. All frequencies are strictly interior and uniformly separated from the endpoints. The fields are finite sums of $K_t$ with coefficients at $-t$ conjugate to those at $t$, where $t=\eta/k$ or $-\eta/k$.

We first approximate this family by $\mathcal J h_0$ with $h_0=e^{-ikt_0\mu}P_0$ and $P_0$ a reflection-conjugate polynomial vanishing at both endpoints. For a summand $b K_t$ put in $P_0$ the term
\[
 -\frac{2b}{k}e^{ikt_0t}
 \frac{(1-\mu^2)(1-(\mu-t)^2/4)^n}
 {\int_{-1}^{1}(1-u^2)(1-(u-t)^2/4)^n\,du}.
\]
The paired terms give the stated reality symmetry. Each normalized nonnegative polynomial concentrates at $t$, uniformly on the compact range of $t$. Indeed the numerator decays exponentially off any fixed neighborhood, while the denominator is bounded below by a positive multiple of $n^{-1/2}$ by integrating within $n^{-1/2}$ of $t$. This proves convergence uniformly on the ball with all required spatial derivatives by uniform continuity of the kernels. The same holds for the first parameter derivatives in $y$ by linearity. The fixed shift in the exponential is harmless here.

Choose $\tau>0$ small and $n$ large so that adding $\tau\cos(kz)$ to this approximation still gives any required closeness. Fix them for the next step. Put $\chi_N=e^{-ikt_0\mu}\mu^{2N}$ and
\[
 A=\int|h_0|^2,\qquad B_0=\Re\int\overline{h_0}\chi_N,\qquad C=\int|\chi_N|^2 ,
\]
with all integrals on $[-1,1]$. The scalar $A$ here is local notation for a norm, not a material. It is strictly positive uniformly, since the approximated fields are nonzero on the ball uniformly for small $y$ by compactness. Take
\[
 M=\frac{k A}{\tau-k B_0+\sqrt{(\tau-k B_0)^2-k^2 AC}},\qquad h=h_0+M\chi_N .
\]
Indeed $B_0,C\to0$ uniformly, as do the $y$ derivatives of $B_0$, and $A$ and its first $y$ derivatives are bounded for fixed $n$. Thus for large $N$ the radical is strictly positive, $M>0$, and $M$ and its first $y$ derivatives are uniformly bounded. Since $\chi_N(\pm1)=1$, (8) holds exactly by the quadratic equation $k C M^2-2(\tau-k B_0)M+k A=0$. The additional field and its required derivatives tend uniformly to zero by $\int|\chi_N|\to0$. Increasing $N$ after choosing $\tau,n$ avoids any need for uniform estimates as $\tau\to0$.

All approximations are therefore small also in the first $y$ derivatives of the two critical values, since the Hessians at the original saddles are invertible and the spatial gradients vanish there. The implicit function theorem, uniformly by compactness, solves the two critical value equations with $y$ close to zero continuously in $\beta$. More explicitly, the fixed point map subtracting the new critical value vector multiplied by the inverse original derivative at zero is a contraction of a small closed ball into itself, first shrinking the ball and then making the approximations sufficiently accurate. This keeps (8) because the calibration held for every $y$. The saddle branch selection and regular-wall continuation of Lemma 4 give the required nearby walls. Smooth closeness follows by taking sufficiently many derivatives in the approximation and applying the Morse lemma with parameters at the crossings. One may interpolate between the original and new fields, correcting their critical values throughout by the same argument, to follow the same branches.

# Theorem. Exact doublets with both incident atoms and optical normalization

## statement
For every $k>0$ and prescribed direction $d$ there are strictly nested legal analytic coaxial axis-touching pairs with different axial midpoints, exactly one lower axial shell eigenvalue and an exact double axial shell eigenvalue at $k^2$, on which the wall plane-integral map has real rank exactly one. Its kernel is spanned by a real entire field (7) satisfying (8). Dividing this field by $\tau$ gives precisely the real part of the coefficient-one plane plus a smooth Herglotz correction. The amplitude predicted by that correction, $f_*=i h/\tau$, has nonzero forward and backward values, reflection-conjugate symmetry up to a constant phase and exact optical equality $2\Im f_*(1)=k\int_{-1}^1|f_*|^2\,d\mu$. Nevertheless the pair is excluded by a four-point determinant on the actual shell, and its complete complex far fields for this plane differ.

## proof
Take the perturbations of Lemma 5 sufficiently small to keep the uniform separation of the first and fourth axial shell eigenvalues from $k^2$, the opposite endpoint signs of the sum of the second and third minus $2k^2$, the simple level in the inner material, and the different midpoints. All these properties persist by the compact-interval argument of Lemma 4. The level $k^2$ is present in the shell and the inner material at each parameter by (7), since the field is nonzero and solves Helmholtz. Choose a zero of the eigenvalue sum minus $2k^2$ as before. The kernel and rank argument of the preceding theorem applies verbatim using $v$ in place of $V$.

For the optical interpretation, a real shell mode $w$ has
\[
 g_w(\omega)=-(4\pi)^{-1}\int_{\partial B}e^{-ik\omega\cdot y}\partial_{\nu_B}w(y)\,dS_y,\qquad \mu=\omega\cdot d .
\]
The imaginary kernel of the outgoing single layer applied to this real pressure is $\mathcal J g_w$, by spherical averaging. In a hypothetical match write $\phi=\Re(\xi U_A)$ on the shell for the kernel projection with $|\xi|=1$ and $\psi=\Im(\xi U_A)$. Thus $\phi=bv$ for some nonzero real $b$. The exterior zero-extension formula $U_A^0=e^{ikz}-S_A^+\partial_{\nu_A}U_A$ follows by comparing distributional sources and imposing outgoing uniqueness. The layer of the real kernel density has zero far field and vanishes outside $A$ by Rellich, using shell Green transfer of $g$. Consequently on the shell
\[
 bv=\Re(\xi e^{ikz})+\mathcal J g_\psi,\qquad f=i\bar\xi\,g_\psi .
\]
The first equality continues to all space. Comparing the endpoint atoms gives $\xi=b\tau=\pm1$ and hence $g_\psi=b h$, since on the axis these are Fourier transforms of finite measures on $[-1,1]$ and the densities are continuous. Injectivity here also follows by differentiating at zero and polynomial approximation. The forced amplitude would be $f_*$ as claimed. Equation (8) gives its optical equality and $f_*(-\mu)=-\overline{f_*(\mu)}$. This identifies the physical normalization of the trial correction without attributing it to any wall pressure.

In fact take any real mode $w$ independent of $v$. The angular function $g_w$ cannot be a nonzero scalar multiple of $h$. Otherwise the outgoing field minus the single layer on $B$ with this density (that is, the field $-S_B^+\partial_{\nu_B}w$) would have the same amplitude, up to that scalar, as
\[
 4\pi P(\partial_z/(ik))\,
 \frac{e^{ik|x-x_0|}}{4\pi|x-x_0|}.
\]
This follows by differentiating the outgoing expansion with constant coefficients, or directly by differentiation of the kernel. Rellich and continuation in the connected exterior punctured at $x_0$ give equality up to the same scalar. The layer is smooth near $x_0$, whereas the displayed multipole has a pole there. On the upward axis ray from $x_0$ the highest derivative of order $\deg P$ contributes a nonzero term of order $|x-x_0|^{-1-\deg P}$, impossible.

It follows that the real columns $\cos kz,\sin kz,\mathcal J g_w,v$ are independent on the open shell. A dependence would extend everywhere, then separate into its endpoint masses and its continuous density on the axis. The latter is a linear combination of $g_w$ and $h$, two nonzero nonproportional functions. Thus all coefficients must vanish. The evaluation vectors span $\mathbb R^4$, so four actual shell points give a nonzero determinant. In a match the preceding formula for $bv$ would put $v$ in the span of the other three columns because $\psi$ belongs to the real doublet and $g_v=0$. This is the announced exclusion. The trial angular amplitude meets the stated symmetry and optical tests but cannot be supplied by the same shell.
