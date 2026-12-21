# Completing the full-circle moment estimate with the low jets

## 1. Conventions and ranges

Use a circle of fixed radius $b>0$ in $x=0$, $\rho=\sqrt{y^2+z^2}$, $t=\rho-b$, $z+iy=\rho e^{i\theta}$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, $d=\sqrt{a^2+u^2}$. The physical frequency is 1. The real field times $\sqrt\rho$ has scalar Fourier equations
$$
        L_n=\partial_x^2+\partial_t^2
                    +1+(1/4-n^2)/(b+t)^2 .                      \tag{RG1}
$$
Choose a fixed disk $d<R_*$ small compared to $b$ with the first Laplace Dirichlet eigenvalue exceeding $2+1/b^2$ after shrinking further if needed for coercivity of $-L_n$ for every $n$. We can take $|t|<b/2$ and any further smallness in the preceding antisymmetric estimate. The disk is the meridional cross-section of the entire solid tube. Take its **zero Dirichlet** Green function for $-L_n$. Use the source region and radial weight
$$
  \mathcal H_r=\{d<r,\ a<-K d^2\},\qquad
  w(d)=\exp\big(-d^{-2}\log^{-\lambda}(e+1/d)\big),
                 \qquad \lambda>1,                               \tag{RG2}
$$
for a fixed $K>0$ chosen later and sufficiently small $r$. A constant positive multiplier of the exponent or a further fixed shrinking of the working radii makes no difference in the argument. For a real linear functional $D$ on finite derivatives at the origin, let $Y_D$ be that functional in the first argument of the Green kernel, viewed as a function of the second argument away from zero. Use as tests the span of
$$
 \partial_x\partial_t^j\quad(j\ge0),\qquad
 \partial_t^j\quad(0\le j\le4).                                  \tag{RG3}
$$
Only finite combinations are taken. By (RG1) this is exactly all antisymmetric jets and all jets through order four, modulo the equation. The odd tests give antisymmetric functions, the latter five symmetric ones. All exponents below use $|n|$.

For a fixed small working circle $d=R$ inside the disk, and $r$ sufficiently small depending on it, we claim the estimate
$$
    \|Y_D\|_{C^1(d=R)}\le C e^{-c|n| R}
                     \|w Y_D\|_{L^2(\mathcal H_r)} .             \tag{RG4}
$$
Here $C^1$ includes both ambient meridional derivatives. The constants may depend on the selected radii and $\lambda$ but are independent of the functional, its order and the Fourier number. The preceding antisymmetric estimate gives the odd case. It suffices to allow a loss $C_r e^{C_1|n|r}$ when separating the odd and the five other tests, where $C_1$ is independent of sufficiently small $r$. Indeed the odd proof has a fixed exponential gain in $R$ once $r$ is sufficiently small, and the symmetric component also has this gain by the same exterior-annulus decay.

## 2. Quantitative separation of the five symmetric tests

Write $v=Y_{D_e}$ with $D_e=\sum_{l=0}^4 A_l\partial_t^l$ on the seam, $A=(A_0,\ldots,A_4)$. In any annulus $c_0 r<d<c_1 r$ with fixed positive bounds the solution satisfies
$$
       \|v\|_{C^j}\le C_{r,j}(1+|n|)^{N_j}|A| .                  \tag{RG5}
$$
For this, against a smooth $L^2$ test supported in a slightly larger annulus use self-adjointness, coercivity and the equation for its inverse near zero. Interior estimates iterated through order six there cost at most polynomial powers of $1+|n|$, since the meridional potential and each fixed derivative have that bound. This first gives $L^2$ in the annulus and then (RG5) on a smaller one.

Conversely $|A|$ is bounded by $C_r e^{C_2|n|r}$ times the $L^2$ norm on $r/4<d<r/2$. Here is a direct estimate without taking any limit of singular expansions. Let $Z_l$ solve the analytic Cauchy problem for (RG1) with $Z_l(0,t)=t^l/l!$, $\partial_x Z_l(0,t)=0$. Then on $d<r$
$$
             |Z_l|+|\nabla Z_l|\le C_r e^{C_2 |n| r}.            \tag{RG6}
$$
For clarity, expand in $x$ as $\sum_{j\ge0}(-1)^j x^{2j}(\partial_t^2+V_n)^j(t^l/l!)/(2j)!$, with $V_n$ the potential of (RG1). On complex $|t|\le 2r$ use $j$ equally spaced analytic radii between $2r$ and a fixed sufficiently small radius $c b$ and Cauchy's derivative estimate. Each application costs at most $C(j^2+1+n^2)$. Divide by $(2j)!$ and use $(j^2+1+n^2)^j\le C^j(j^{2j}+(1+|n|)^{2j})$. On $|x|\le 2r$ the first sum is geometric for small $r$, the other bounded by an exponential series in $C(1+|n|)r$. Cauchy estimates on smaller disks prove (RG6). Now pair the distributional equation for $v$ with $Z_l$ times a smooth cutoff equal to one through $d=r/4$ and vanishing before $r/2$. The pairing gives $A_l$ exactly, and the commutator is controlled by (RG6). This proves the converse.

Take a disk $B_-$ of radius $c_3 r$ strictly within that annulus near the negative diagonal $a=u<0$. It lies in the measured region together with its reflection, for all sufficiently small $r$. We have
$$
     |A|\le C_r e^{C_4 |n| r}\|v\|_{L^2(B_-)}.                    \tag{RG7}
$$
Indeed propagate smallness from this disk to $r/4<d<r/2$ by a fixed number of chained three-ball inequalities on the enlarged annulus, with exponents independent of $r,n$. To check the uniformity directly lift to the harmonic function of four real variables
$$
          e^w e^{in\theta}\,v(x,t)/\sqrt\rho .
$$
Here $w$ is the extra coordinate in this formula only. It is harmonic by (RG1). On any ball centered at $w=0$ in the specified region the norm of this function is controlled by the meridian norm on the projected disk. Conversely the meridian norm on a concentric smaller disk is controlled by that ball norm, with only radius factors since the modulus is independent of angle. All local charts are uniformly comparable for small $r$. The squared ball norms of a harmonic function are log-convex as functions of log radius by the expansion in orthogonal homogeneous harmonics. Use balls with radii fixed multiples of $r$ and chains in one fixed longitude, taking finitely many to cover the scaled annulus. This gives for some fixed $\mu>0$ the bound
$$
 \|v\|_{L^2(r/4<d<r/2)}
    \le C_r \|v\|_{L^2(B_-)}^\mu
                   ((1+|n|)^N |A|)^{1-\mu}
$$
by (RG5). Combining with the converse to (RG5), and absorbing polynomial factors into $C_r e^{|n|r}$, proves (RG7), also when $A=0$.

On $B_-$ one has $2v=Y_D+Y_D\circ M$. Thus (RG7) bounds the coefficient size by $C_r e^{C_4|n|r}\|wY_D\|_{L^2(\mathcal H_r)}$. The full weighted norm of $v$ is at most $C_r(1+|n|)^N|A|$: on dyadic annuli in $d<r$, (RG5) costs only a fixed inverse power of the annulus radius by its proof with rescaled interior estimates and the global coercive inverse. The weight absorbs these powers. Hence the odd measurement is bounded with the announced loss by the triangle inequality. For the symmetric output at $R$ use (RG5),(RG7) at $d\asymp r$ and then exterior-annulus decay with zero outer data. Explicitly for $|n|$ sufficiently large, $L_n$ has potential at most $-c_b^2 n^2$. The positive comparison $\exp(-c_b |n|(d-r))$ is a supersolution for $-L_n$ on $d>r$. The maximum principle bounds each component by its inner supremum times this factor, and the gradient estimate on balls a fixed fraction of $R$ uses just polynomial losses. Bounded frequencies use coercivity or (RG5). This proves (RG4) by choosing $r/R$ small. The constants in the exponential losses preceding that choice are independent of $r$, unlike the unrestricted prefactor $C_r$.

## 3. A simultaneous real correction

Let $B$ be a real homogeneous solution in the physical tube $d<R_1$, $R_1>R$. In this chapter we use the conjugated field $B=\sqrt\rho\,B_{\rm phys}$, and the same convention for other real solutions. For each normalized Fourier coefficient $B_n$ the functional on tests determined by
$$
 \langle wY_D, X_n\rangle_{L^2(\mathcal H_r)}=-D B_n(0)
                                                                    \tag{RG8}
$$
has norm at most $C e^{-c|n|R}\|B_n\|_{C^1(d=R)}$. The pairing in (RG8) is real bilinear with real tests, extended by solving separately on the two real coordinates of the datum. Use Green's identity on $d=R$ between $B_n$ and $Y_D$, justified distributionally by a cutoff as for (RG6). Then apply (RG4). Consequently there is a bounded linear choice $X_n$ in the real closed span of the weighted tests, with the two coordinates paired by conjugation at opposite frequencies. The Cauchy circle norm here is bounded by $C\|B\|_{L^2(d<R_1)}$ by the usual fixed interior estimates for $B_{\rm phys}$ before taking Fourier coefficients.

Write $\mathcal H$ for the real Hilbert space of these closed spans in square-summable Fourier sequences, with $X_{-n}=\bar X_n$. By (RG8) we have a linear map $\mathfrak T:B\mapsto X$ into $\mathcal H$. For any $X$ in this Hilbert space let $\mathcal P X$ be the conjugated Dirichlet solution in the **whole original tube** $d<R_*$ with source $w X$, extended by zero outside the source region for the right side. In physical units the source is divided by $\sqrt\rho$ and $-\Delta-1$ is used. The variational inverse is bounded by coercivity and the angular decomposition. In particular its kernel near the middle of the tube is the real physical fundamental solution $\cos |X-Y|/(4\pi|X-Y|)$, with the corresponding smooth multiplier factors, plus a jointly real analytic correction there. Here $X,Y$ in the kernel denote spatial points only. To see the analytic bound one can subtract this fundamental solution, solve with its negative boundary value, and use analytic dependence of the latter on the interior source position with the bounded Dirichlet inverse and interior analytic estimates. All radii used for this assertion are strictly inside the larger tube. We can also use the physical Euclidean volume form directly, with the conversion of densities above.

Every derivative of $\mathcal P X$ at the seam from the side separated from the sources is obtained by differentiating the kernel under the integral. The next chapter proves the smooth and Taylor remainder estimates justifying this assertion. The meridional Fourier version gives (RG8), hence
$$
        B+\mathcal P\mathfrak T B
    \quad\text{has zero jets through degree four and zero
    antisymmetric jets to every order on the full circle}.          \tag{RG9}
$$
Here degrees count transverse derivatives. The missing higher normal derivatives are obtained from (RG1), since its potential is independent of $x$. All angular derivatives of these identities follow from smoothness. Only the **correction to an analytic reference**, not the desired total field, is made zero to low order. In particular (RG9) does not impose all the reflection-even coefficients at subsequent degrees.
