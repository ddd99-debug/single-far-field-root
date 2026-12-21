# A high-frequency obstruction for the special infinite-order Airy data

This is a local countertest. It uses real shape changes, exact Helmholtz solutions in the collar and exact mirror symmetry of the fields. Its very small two-wall residual is for the linearized traces, and is nonzero. No exterior realization is used or claimed. In particular a nonlinear uniqueness argument need not imply the estimates obstructed here.

## 1. The wedge and the test

Use $a=(\rho-b-x)/\sqrt2,\ u=(\rho-b+x)/\sqrt2$ in (AR3a) with the same $\theta$. Reflection $M$ interchanges $a,u$. Write the first reference wall as $u=h_0(a)$ and the second as $a=h_0(u)$, with $h_0=O(a^3)$ analytic, interchanging the names of the walls if necessary. Work on the local union of the two fluids
$$
  \mathcal W=\{u>h_0(a)\}\cup\{a>h_0(u)\}.
$$
The two negative arms are boundary, the two positive arms interior. On both full reference walls the conjugated reference field $Y_0=e^{i\theta}V$ is zero. In particular
$$
                 p_0(a)=V_u(a,h_0(a))=\sqrt b\,a+O(a^2).
$$
For a real graph variation $H(a,\theta)$ on the first wall use the same graph variation after reflection on the second. In this section a field variation $\dot Y$ must satisfy the *homogeneous* three-dimensional physical equation for $\dot Y/\sqrt\rho$ throughout $\mathcal W$, be invariant under $M$, and be flat along the seam. The linearized discrepancy on the first full wall is
$$
    \mathcal E(a,\theta)=e^{-i\theta}\dot Y(a,h_0(a),\theta)
                                    +p_0(a) H(a,\theta).            \tag{AT1}
$$
The reflected discrepancy is identical. Equivalently $\Re\mathcal E=0$ determines the real displacement and $\Im\mathcal E$ is the trace of the second phase.

Fix any sufficiently small $t>0$ and work to radius $3t$ about the seam in the meridian. Let $n\ge 1$ be an integer and $L$ a large real parameter. There are constants $C_0,c>0$ uniform for small $t$ such that for
$$
                         L\ge C_0(1+nt)
$$
one can attain, for every fixed $j$,
$$
\begin{split}
 &\|H(-t,\cdot)\|_\infty\ge c t,\qquad \Re\mathcal E=0,\\
 &\|H/t\|_{C^j_t}+\|\dot Y/t^2\|_{C^j_t}\le C_j(1+L)^j,
       \qquad \|\mathcal E/t^2\|_{C^j_t}
                                      \le C_j e^{-cL}.           \tag{AT2}
\end{split}
$$
Use the ordinary $C^j$ norm in coordinates scaled by $t$ in the meridian and on angular intervals of length $t$, uniformly over the circle. Thus each derivative costs the factor $t$ before taking its sup norm. The height has angular frequencies $\pm n$, all its seam jets vanish, and the field uses the two shifted frequencies in the exact physical equation. There is no replacement of the angular potential by its value on the seam.

## 2. A holomorphic datum peaked on the first negative arm

Choose the holomorphic coordinate $z$ by
$$
                a+i u=z+i h_0(z).
$$
The first wall is the real axis $z=a$. Let $\eta=\bar z$ on the real fluid, with its independent complexification. The second wall is tangent to the imaginary axis. In $\mathcal W$ take $\arg z$ from near $-\pi/2$ to $\pi$, so $\arg\zeta=\arg z-\pi$ for $\zeta=-z/t$. At the upper end the first negative arm is exactly $\arg\zeta=0$. For $t$ sufficiently small the range lies in $[-3\pi/2-\delta,0]$, with $\delta>0$ fixed small. The other three arms stay a fixed angle away from zero in this convention.

Choose $\alpha=1/8$, $\phi=\pi/3$ and use the indicated determination in
$$
 B(z)=\exp[-L\Psi(-z/t)],\qquad
 \Psi(\zeta)=e^{i\phi}\zeta^\alpha+e^{-i\phi}\zeta^{-\alpha}
                                                    -2\cos\phi .
$$
Writing $r=|z|$ and $\gamma=\arg\zeta$,
$$
 \Re\Psi=( (r/t)^\alpha+(t/r)^\alpha )\cos(\phi+\alpha\gamma)
                                                  -2\cos\phi .
$$
The angle $\phi+\alpha\gamma$ stays in a compact subinterval of $(0,\pi/2)$. It follows that
$$
       \Re\Psi\ge c\big(|\gamma|+R(r)\big),\qquad
       R(r)=(r/t)^\alpha+(t/r)^\alpha-2 .                         \tag{AT3}
$$
In particular $B(-t)=1$. At fixed positive angular separation, the bound is exponentially small in $L$, and along every direction it decays faster than powers at the tip. The same formula defines $B$ slightly beyond both sides of the sector away from the tip.

## 3. Exact solutions with this diagonal datum

For mode $m=1+n$ or $m=1-n$ conjugation by $\sqrt\rho$ gives
$$
    \Big(\partial_a^2+\partial_u^2+
                   1+(1/4-m^2)/\rho^2\Big)y_m=0 .
$$
In $(z,\eta)$ this becomes $(y_m)_{z\eta}=c_m(z,\eta)y_m$ with $c_m$ analytic on a fixed polydisc and $|c_m|\le C n^2$. It includes the factor $-1/4$ times the analytic conformal metric factor times the displayed potential. Seek a function holomorphic for $z$ in the punctured sector and $\eta$ in a disc, via
$$
 D_m(z,\eta)= B(z)+
           \int_z^\eta\int_0^z c_m(\xi,s) D_m(\xi,s)\,d\xi\,ds .    \tag{AT4}
$$
The second-variable integral uses straight segments. At first take the first-variable path radially. Differentiating first in $\eta$ gives the required equation, and $D_m(z,z)=B(z)$.

For a term of order $j\ge1$ in the successive substitution of (AT4), let $\Gamma$ be the reverse first-variable path from $z$ to zero, of length $\ell$. Put $D=|\eta-z|$. The absolute bound is
$$
 \frac{(C n^2)^j}{j!(j-1)!}\int_0^\ell
       S^{j-1}(D+S)^j |B(\Gamma(S))|\,dS .                         \tag{AT5}
$$
Indeed in the successive first-variable integrals use the ordered arclengths $0=S_0\le S_1\le\cdots\le S_j=S$. In the other variable let $\eta_0=\eta$, and $\eta_i$ run on the segment from $\Gamma(S_{i-1})$ to $\eta_{i-1}$. Write $d_i=|\eta_i-\Gamma(S_{i-1})|$, using ordinary lengths as integration elements. Then $d_1\le D$ and $d_{i+1}\le d_i+S_i-S_{i-1}$. Thus $d_i-S_{i-1}$ decrease in $[-S,D]$, so the second integrations have volume at most $(D+S)^j/j!$. The previous first-variable lengths give $S^{j-1}/(j-1)!$. This proves (AT5).

In particular the radial calculation converges normally, with bound
$$
  |D_m(z,\eta)|\le \exp(C n\sqrt{r(D+r)})
                                     \sup_{0<s\le1}|B(sz)| .      \tag{AT6}
$$
Use $\sum x^{2j}/(j!)^2\le e^{2x}$. The same construction works in a slightly larger sector than the one used in (AT3), where the angle in the cosine remains strictly inside $(0,\pi/2)$. Each term is holomorphic there in the first variable and in the second disc. This follows successively by holomorphic integration and uniform decay at the initial endpoint, or by differentiating integrals with the endpoint first truncated. The decay at zero permits path deformations inside this sector by shrinking a connecting arc about zero. Thus every term can equally be computed by a simple path with an initial radial part from zero and a circular arc to $z$, and with its initial subpaths in iterated integrals. All paths and segments here stay in the fixed polydisc by smallness of $t$.

## 4. Uniform bounds even when $nt$ is large

On real points $\eta=\bar z$ away from the first negative arm, (AT6) and (AT3) give $C\exp[-cL(1+R(r))]$, provided $C_0$ is sufficiently large. Indeed $r\le4t$ and the radial minimum of $R$ on the segment is $R(r)$ for $r\le t$, zero otherwise, with $R$ bounded for $t\le r\le4t$. This argument also works on complex polydiscs of radius $c_1 r/L$ about these real points, by retaining a smaller fixed angular separation.

Near the first negative arm let $\Gamma$ first turn by a small fixed clockwise angle at radius $r$, then go radially to zero. On the circular part the angular gain is proportional to $S/r$. On the radial part a fixed angular gain has already occurred and $S/r$ stays bounded. Also $D\le C r|\gamma|$ on the real slice. Consequently
$$
 |B(\Gamma(S))|
       \le C\exp[-cL R(r)]\exp[-c L(D+S)/r] .                     \tag{AT7}
$$
This remains true on the preceding complex polydiscs, with $r$ taken at the real center. The changes of initial angle are $O(1/L)$, changes of $D$ are $O(r/L)$ and changes of the initial radial expression are at most $C(1+R(r))/L$. On the radial portion use the same minimum argument as after (AT6). Decrease $c$ and increase the absolute prefactor. This also covers slight excursions across the negative arm in these polydiscs.

Substitute (AT7) in (AT5). Bound $S^{j-1}$ by $(D+S)^{j-1}$ and extend the resulting integral in $D+S$ to the positive half-line. The order $j$ term is at most
$$
 C e^{-cL R(r)}
      \frac{(C n^2)^j(2j-1)!}{j!(j-1)!}
                   \left(\frac{r}{cL}\right)^{2j}.
$$
This is summable with a uniform bound for the same choice of a sufficiently large $C_0$. Thus $D_m$ is bounded by $C e^{-cL R(r)}$ in these polydiscs. Cauchy estimates cost at most $C_j(L/r)^j$ for any fixed meridian derivatives. For $r\le t/2$ the exponential absorbs arbitrary powers of $t/r$ while keeping exponential decay in $L$. In particular the restrictions
$$
                      d_m(a,u)=D_m(z,\bar z)
$$
are smooth flat solutions at the seam, of size at most $C_j(1+L)^j$ in scaled norms. They and their derivatives have the exponential estimate on the other three arms. The construction on both sides of the sector gives these estimates up to the actual boundaries. Extension by zero jets at the seam can also be interpreted by cutting off angularly in a slightly larger sector, using (AT3) with a slightly smaller positive radial coefficient near zero.

## 5. Real shape, symmetry and size of the defect

Set $s_m(a,u)=d_m(a,u)+d_m(u,a)$ and
$$
  \dot Y=\tfrac12 t^2 e^{i\theta}
           \big(e^{in\theta}s_{1+n}+e^{-in\theta}
                                         \overline{s_{1-n}}\big).
$$
This is an exact mirror-even solution in the stated sense, since reflection leaves $\rho$ invariant. On the first wall $d_{1+n}=d_{1-n}=B(a)$ by (AT4). Thus the unswapped terms give $t^2\Re(e^{in\theta}B(a))$ after dephasing. The swapped terms are exponentially small by §4. Take
$$
                H=-\frac{\Re(e^{-i\theta}\dot Y)}{p_0}
$$
on the wall. The division is smooth and flat across zero. In the estimates it costs only the factor $1/t$ and the scaled derivative powers already allowed, by the tip bound of §4 and the simple zero of $p_0$. Taking $\theta=0$ at $a=-t$ gives the lower bound in (AT2). Each scaled angular derivative costs at most $C(1+nt)$. These facts prove (AT2).

For completeness the discrepancy in this particular construction cannot be identically zero. If it were, the two unswapped $d_m$ would have identical trace also on the second wall, since the first-wall unswapped traces agree and vanishing for all $\theta$ identifies the complex coefficient of the difference when $n\ne0$. Write the second wall in these coordinates as $\eta=\sigma(z)$ by analytic complexification, where $\sigma(0)=0$, $\sigma'(0)=-1$. Hence $D_{1+n}(z,\sigma(z))=D_{1-n}(z,\sigma(z))$ by analytic uniqueness from the interior arm.

To see the contradiction, (AT4) on this curve takes the form
$$
       D_m(z,\sigma(z))=B(z)+\int_0^z K_m(z,\xi)B(\xi)\,d\xi .
$$
Here the kernel is analytic near zero for fixed $n$. Indeed the first term is $\int_z^{\sigma(z)} c_m(\xi,s)\,ds$. In subsequent terms retain the deepest first-variable coordinate $\xi$ and integrate the others on the ordered segment from $z$ to $\xi$. Use the same second-variable segments and (AT5) with $S\le |z-\xi|$ for these outer integrals. This gives normal convergence on a small polydisc also for independent complex $z,\xi$, since the $j$th kernel is bounded by
$$
     (C n^2)^j |z-\xi|^{j-1}
          (|\sigma(z)-z|+|z-\xi|)^j /[(j-1)!j!] .
$$
All such integrals are holomorphic in their endpoints by affine parametrization. The kernel has a common factor $\sigma(z)-z$ from the outer second-variable segment. After division the terms with $j\ge2$ vanish on $\xi=z$, since at least one ordered first-variable integral remains. For the difference of the two divided kernels the diagonal value at zero is therefore $c_{1+n}(0,0)-c_{1-n}(0,0)\ne0$. The putative identity implies a homogeneous Volterra equation with this divided kernel. Differentiate along any short fixed ray and use that its diagonal is bounded away from zero. This gives $|B(z)|\le C_n\int_0^{|z|}|B(s e^{i\arg z})|ds$, impossible for the given nonvanishing datum. This check is for the constructed fields only.

## 6. What this obstructs and what remains

At fixed $t$, take $L=C_0(1+nt)$ and let $n\to\infty$. Multiply both field and height in (AT2) by $e^{-\sqrt L}$. This family tends to zero in every fixed smooth norm, without a uniform positive width and bound for angular analytic continuation at the scale $t$. Indeed a Fourier coefficient of the height at $a=-t$ has size at least $ct e^{-\sqrt L}$, by the two-frequency formula for the real height. A uniform analytic strip would give exponential decay in $n$. For any prescribed $\delta>0$ and fixed $j$, an estimate bounding the height sup norm by $C\|\mathcal E\|_{C^j}^{\delta}$ fails on this family, even with arbitrary fixed a priori smooth bounds on it. One can also take fixed $n$ and let $L\to\infty$ for the stability failure driven by meridian concentration alone. All these tests preserve the full zero jets.

For an actual displacement the quadratic remainder matters. For example use $Y_0+\lambda\dot Y$ in the local chart and the graph $u=h_0(a)+\lambda H(a,\theta)$. For small $|\lambda|(1+L)^2$ the graph is in the region covered by the real restrictions of §4, since $|H|\le C|a|$ and the solution extends a distance comparable with $|a|/L$ past each negative arm. Its dephased trace divided by $t^2$ is bounded in sup norm by
$$
                    C\big(|\lambda|e^{-cL}
                                 +\lambda^2(1+L)^2\big).
$$
This follows by Taylor expansion at the reference wall, with the first trace exactly (AT1) and the derivative bounds above. At $|\lambda|=e^{-\sqrt L}$ the quadratic allowance is far larger than the linear discrepancy. Thus the countertest does not refute a quadratic sign or a solution-dependent compatibility argument. These fields have no imposed behavior at infinity. In particular neither a nontrivial exact wall nor a single-wave counterexample follows.
