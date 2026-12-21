# An actual four-arm obstruction at a logarithmic rate of flatness

## 1. The physical assertion

Use the one circular orthogonal mirror seam and the analytic rotational meridian reference of **edge-sharp-four.md** §1. The two real-analytic reference sheets are the meridian arc through the seam with tangent $\rho-b=x$, revolved, and its mirror. They are required only locally. Let the comparison field
$$
        \mathcal T=e^{i\theta} V(x,\rho-b)/\sqrt\rho
$$
be Helmholtz, even in $x$, with $V$ real analytic and real, vanishing on both reference sheets. Assume its normal derivative after removal of $e^{i\theta}$ vanishes simply in the transverse coordinate at the seam. For example (AR3a) of **airy-collar.md** gives precisely these hypotheses.

The two **actual** walls are those of the prescribed legal $A$ and $MA$ under the coefficient-one plane wave parallel to the mirror. The angle convention is that of **edge-sharp-four**, $z+iy=\rho e^{i\theta}$. The crossing is visible, with the connected local common fluid lying in the unbounded common component. Assume all jets of the true total on $A$ agree with $\mathcal T$ along the whole seam. Write its wall in a rotational analytic chart $X(A,U,\theta)$ with reference sheet $A=0$ and $U$ increasing towards $x>0$ on the sheet, as $A=H(U,\theta)$. The transverse chart is regular, and $A$ increases into the fluid. Here $A$ in the chart is a coordinate, not the whole obstacle.

For a fixed $d_0>0$ put
$$
              \lambda(r)=\exp(-d_0(\log r)^2),\qquad r>0.
$$
Assume on **both** signs of $U$ the estimates
$$
       |\partial^j H(U,\theta)|\le C_j |U|^{-D_j}\lambda(|U|)
                           \quad(0<|U|<r_0),                       \tag{L1}
$$
for each fixed derivative in $U,\theta$, with arbitrary finite $D_j$. No analyticity of the actual wall at the seam or on the hidden side is assumed.

**Theorem.** At a true match each fixed nonzero angular Fourier coefficient on the exposed side satisfies, for every finite $L$,
$$
                   |H_n(U)|\le C_{n,L} U^L\lambda(U),
                           \qquad U>0.                            \tag{L2}
$$
Thus a nonzero lower bound $c U^D\lambda(U)$ along any sequence to zero in one such fixed coefficient rules out matching. The estimates are not uniform in $n$. This is a statement about a finite deformation with the actual wall in (L1), not about its linearization. The decay in (L1) is slower than every $\exp(-c r^{-\alpha})$, $\alpha>0$.

Call a function negligible below if it is $O_L(r^L\lambda(r))$ for every fixed $L$, and smoothly negligible if this remains true through every fixed derivative. Arbitrary polynomial losses and a fixed multiplicative change of the radial argument are harmless for these estimates, since
$\lambda(cr)/\lambda(r)=e^{-d_0(\log c)^2}r^{-2d_0\log c}$. Bounds below use small radial intervals on which $\lambda$ is increasing. Smooth functions flat in the usual sense will instead be called flat. Multiplying a function satisfying (L1) by any smooth flat function gives a smoothly negligible function.

## 2. The true fields on a fixed meridian sector

Suppose matching. In the real meridian coordinates $\zeta=\rho-b+ix,\ w=\bar\zeta$ use the **reference** sector $\Omega$ of **edge-sharp-four**, §2. Take smooth local extensions of the true own fields through their respective walls. Only ordinary smooth extension is needed, for instance the smooth boundary extension in flattened charts. In the half $\Im\zeta<0$ of the reference sector use the extension of the $A$ total. In the other half use the reflected extension of the same total. These agree around the positive real bisector by the visible equality, since a fixed narrow cone about that bisector is in both actual fluids. The piecewise choice $\widetilde{\mathcal U}$ is smooth for $r=|\zeta|>0$, mirror even, and differs from $\mathcal T$ by a flat function with uniform flatness through all fixed derivatives at the vertex. Indeed both smooth extensions have the indicated same jets by hypothesis and reflection covariance. The only points where the chosen extension might fail the equation are in the thin gaps at the two hidden arms. There its Helmholtz residual with every fixed derivative is smoothly negligible. The distance to the corresponding actual wall is at most $C r^{-D}\lambda(r)$ by (L1) and the regular coordinates. The residual and all its derivatives vanish to every order on that wall by the true equation in the own fluid. Taylor along a short transverse segment gives the assertion. No equality of true fields in a separate hidden fluid is used here.

Let
$$
           Z=\sqrt{\rho}\big(\widetilde{\mathcal U}-\mathcal T\big).
$$
On the reference first wall, in the signed real coordinate $U=s$ on the two arms, the trace satisfies
$$
       Z(X(0,s,\theta))=-e^{i\theta}p_*(s)H(s,\theta)
                             +\text{smoothly negligible},          \tag{L3}
$$
where $p_*(s)=\partial_A V(X(0,s,\theta))$ is independent of angle and vanishes simply. The notation for $V$ means substitution of the two meridian coordinates of $X$. For $s<0$ the actual trace is zero at $A=H$ by the physical boundary condition of $A$. For $s>0$ the opposite field is zero there by visible matching, so the same statement holds for the chosen extension. Subtract these traces at $H$ from those at zero. The variation of the $Z$ part is $H$ times a smooth flat function with all derivatives, by the integral formula on the segment, and the second-order error in $V$ is $O(H^2)$ with the corresponding derivative bounds. This proves (L3).

Fix $n\ge1$. Define $y_+$ as the coefficient of $Z$ of order $1+n$, and $y_-$ as the value conjugate of the coefficient of order $1-n$. They are each even and flat, and satisfy the corresponding (F3) with smoothly negligible residual. Since $p_*$ and $H$ are real, (L3) proves
$$
                    y_+-y_-=\text{smoothly negligible}             \tag{L4}
$$
along **both** arms, with derivatives along the arms. This statement uses a fixed frequency and integrates all the original angular modes in the product errors. There is no approximation by a truncated physical solution.

## 3. A quantitative split, allowing residuals

Use for each mode the kernel and the integral defining $F(\zeta,w)$ in **edge-sharp-four**, §2. This time fix the paths as follows. On each circle use the linear interpolation of its two boundary angles for $\Omega$ to label points by a number in $[0,1]$. Connect each point to zero with that label fixed as radius increases. The paths are paired by reflection. Their derivatives with respect to the endpoint cost at most fixed powers of $r^{-1}$ in each fixed order, as follows by writing the path with radius $tr$ for $0\le t\le1$ and using the analytic boundary angle functions. These assertions hold up to each side. Both $F$ are flat in $\zeta$ and holomorphic in $w$ separately on a common small disk in the latter variable. Formula (F4) is still exact, since the two path integrands add to the exact differential of $Hy$ when $w=\bar\zeta$, with $H$ here denoting the Riemann kernel.

Use Wirtinger derivatives in the first variable. Uniformly for the second variable on a smaller fixed disk,
$$
        \partial_{\bar\zeta} F,\qquad
        \partial_\zeta\partial_w F+cF
                     \quad\text{are smoothly negligible}.          \tag{L5}
$$
In fact, the path variation in the derivative of the integral is the usual endpoint term plus the integral of the exterior derivative of the form contracted with the path variation, in addition to differentiating the kernel parameters. This follows by differentiating the parametrized integral and integrating by parts in its parameter. The exterior derivative is, up to orientation, the kernel times $y_{\xi\eta}+cy$ on the real slice. Thus the extra integrals and all their fixed derivatives are smoothly negligible. The kernel is analytic on the entire small bidisk and all radii along the path are at most $r$. The remaining endpoint and kernel terms give (L5) exactly as in §2 there. In particular, along any analytic real curve $\zeta=g(s)$ in the closed sector with $|g(s)|\asymp s$ and bounded derivatives for $s\ge0$, integration yields
$$
 F(g(s),w)=f(g(s))-\int_0^s g'(t)
         \int_0^w c(g(t),\eta) F(g(t),\eta)\,d\eta\,dt
                          +\text{smoothly negligible},            \tag{L6}
$$
where $f(\zeta)=F(\zeta,0)$. This also holds after fixed $w$ derivatives, by the chain rule and (L5).

## 4. Two half-disks and a weighted Cauchy formula

Let $g(s)$ now be the complex meridian parametrization of $X(0,s,\theta)$ and $g^*(v)=\overline{g(\bar v)}$. Thus $g(0)=0$, $g'(0)$ is a positive multiple of $1+i$. The two analytic germs carry the **lower** and **upper** half-disks, respectively, into $\Omega$ including the boundary values on their diameters. Indeed $g$ sends the real diameter to the first reference wall, positive parameters to the exposed side and negative ones to the hidden boundary. Its lower half near zero lies on the fluid side of that wall. Check the other half by conjugation. For $D=F_+-F_-$ define a function on a small disk in $v$ by
$$
 C(v)=
   \begin{cases}
         D(g(v),g^*(v)),&\Im v<0,\\
        -D(g^*(v),g(v)),&\Im v>0 .
   \end{cases}                                                    \tag{L7}
$$
Both pieces are flat with all derivatives. Each $\bar\partial C$ is smoothly negligible by (L5). The jump on the diameter is precisely the quantity (L4), by the exact splitting. Its tangential derivatives are smoothly negligible. The same is true for the jump of any fixed real derivative, by expressing each normal derivative in terms of the tangential derivative and $\bar\partial$.

We claim $C$ is smoothly negligible on both closed half-disks. Here is the estimate, including the trace. Apply it to either $C$ or a fixed derivative. On one half-disk subtract the jump, with the appropriate sign, extended by its value at the real coordinate times a smooth cutoff of the imaginary coordinate divided by the absolute real coordinate. Take this cutoff one at zero and zero for ratio of modulus at least one, with zero extension when the real coordinate vanishes. This removes the jump by a smoothly negligible term: on the support, the modulus of the real coordinate is comparable to the full radius. The resulting function $B$ is continuous and piecewise smooth, flat through all one-sided derivatives, and $\bar\partial B$ is bounded by $C_L r^L\lambda(r)$ on each half for every fixed $L$. There is no line measure on the diameter.

For $r=|v|$ use the Cauchy formula with area term on a fixed smaller disk, applied to $B(w)/w^N$ and multiplied by $v^N$. The inner boundary disappears by flatness for each finite integer $N$. The estimates also hold on the diameter by continuity, since the local area kernel has integrable singularity. The outer term is bounded by $C(r/R_0)^N$ for a fixed radius $R_0$. The area term is bounded by a fixed multiple of
$$
        C_L r^N\sup_{0<t<R_0} t^{L-N}\lambda(t)
               \le C_L r^N \exp((N-L)^2/(4d_0)),
$$
using the uniformly bounded integral of $|w-v|^{-1}$ on the disk. Choose $N$ nearest to $2 d_0\log(1/r)+L$. Completion of the square gives $C'_L r^L\lambda(r)$ for the area term. The outer term has logarithm at most $-2d_0\log^2(1/r)+O_L(\log(1/r))$, also sufficient. Reinstating the jump correction proves the claim. In particular no first-order loss of the coefficient $d_0$ in the exponential is incurred.

## 5. Inverting the two identities

Use the analytic reference Schwarz function $R=g^*\circ g^{-1}$ of **edge-sharp-four**, §3. At $\zeta=g(s)$ on the exposed side, $s>0$, the lower trace of (L7) and its upper value at $v=(g^*)^{-1}(g(s))$ give
$$
       D(g(s),R(g(s))),\qquad D(g(s),R^{-1}(g(s)))
                           \quad\text{smoothly negligible}.        \tag{L8}
$$
Indeed the second parameter is $is+O(s^2)$, in the upper half-disk, and both radial scales are comparable. This avoids a continuation of an uncontrolled real-axis error into a complex sector.

For $s>0$ set $M(s)=\max_{0\le t\le s,\pm}|f_\pm(g(t))|$. On $0\le t\le s$, $|w|\le C s$, (L6) gives
$$
 \begin{split}
  |F_\pm(g(t),w)-f_\pm(g(t))| &\le C_n s^2 M(s)+E(s),\\
  |\partial_w F_\pm(g(t),w)| &\le C_n s M(s)+E(s),
 \end{split}
$$
where each $E(s)$ denotes an error negligible to every polynomial order relative to $\lambda(s)$. Use the supremum of (L6) first to absorb the term with coefficient $C_n s^2$ for small $s$. Then (L8) gives $|f_+(g(s))-f_-(g(s))|\le C_n s^2 M(s)+E(s)$. Subtract the two instances for $D$ in (L6) at the arguments (L8), and divide by $R(g(s))-R^{-1}(g(s))$, which vanishes simply. The resulting expression
$$
 \int_0^s g'(t)\int_0^1
          (c_+F_+-c_-F_-)(g(t),w_h(s))\,dh\,dt,\qquad
 w_h(s)=h R(g(s))+(1-h) R^{-1}(g(s)),
$$
is smoothly negligible. Differentiate in $s$. By the preceding bounds the differentiated integrand integrated up to $s$ is bounded by $C_n s M(s)+E(s)$. At the endpoint replace the coefficients by their values at zero and the two $F$ by $f$, with the same error. Since $g'(0)\ne0$, this gives
$$
 |c_+(0,0) f_+(g(s))-c_-(0,0) f_-(g(s))|\le C_n s M(s)+E(s).
$$
The two constants differ by $-n/b^2$. Combining the bounds and taking the supremum gives $M(s)\le C_n s M(s)+E(s)$, so both $f_\pm(g(s))$ are negligible.

To use the actual trace (F4) we need the same estimate at $\overline{g(s)}=g^*(s)$. At this point (L8) follows from the upper trace and the lower interior value at $v=g^{-1}(g^*(s))=-is+O(s^2)$, interchanging $R$ and $R^{-1}$. Equations (L6) and the calculation just made along $g^*(s)$ give the same negligibility. By (F4) the traces of $y_\pm$ themselves on the exposed arm are now negligible. Relation (L3) and the simple zero of $p_*$ prove (L2).

The derivative versions of (L1) ensure the smooth jumps used in §4. The argument does not assert (L2) for arbitrary unrestricted smooth flat walls or exclude profiles whose nonrotating angular mass moves entirely to frequencies tending to infinity. Its input from **edge-sharp-four** is the elementary kernel and trace splitting in §2 and the Schwarz coordinates in §3. It does not assume the existence of a path of matched shapes.
