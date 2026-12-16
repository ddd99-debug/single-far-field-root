# NTC31. A sharp countertest to eliminating positive indices by local jets and radiation alone

Keep the real fixed $k>0$, the exact incident field $p=e^{ikz}$ and actual three-dimensional outgoing point kernels. Allow an arbitrary nonempty open **bounded** interval on the axis for the source locations. Take finitely many distinct meridian points with $\rho_i>0$, outside the source interval. At each point choose $t_i\in(0,1)$ and a real number $b_i\ne0,\pm1$. For $b_i>0$ prescribe a strict nondegenerate maximum or a saddle of $L_{t_i}$ there, and for $b_i<0$ prescribe a strict nondegenerate minimum or a saddle. The values $K=\rho_i b_i$ may be required at those points. All these choices can be realized simultaneously by a field
\[
      u=p+\sum_j c_j\,
        \frac{\exp(ik\sqrt{\rho^2+(z-s_j)^2})}
                         {\sqrt{\rho^2+(z-s_j)^2}},
\]
with finitely many real $s_j$ in the proposed interval.

Moreover fix the far amplitude $a_D(c)$ of **any** actual axial sound-soft obstacle for this wave, $c=\cos\theta$, in NTC31-projective's convention. The auxiliary field may have the same amplitude jets of any prescribed finite orders at finitely many distinct angles in $c$, including both poles, the same total squared norm, and arbitrarily small $L^2(S^2)$ distance to $a_D$. In particular it has the exact optical identity. One may also require equality of the complex moments against any fixed finite list of zonal $L^2$ tests whose span does not contain $a_D$.

This construction omits the physical boundary condition and does **not** match the complete complex amplitude. It tests the possibility of using only pointwise critical equations, the pure end, the optical identity and finite angular information to forbid these extremal types. It is not a pair of scatterers.

## 1. Local critical jets

Use a single designated point first and suppress its index. Specify
\[
 u=0,\quad Y=1,\quad v=i b,\qquad
       Y_\rho=-1/\rho+kt b,\quad Y_z=ikt .
\]
The axial Helmholtz equation supplies $u_{zz}$. In N223 these jets give $P=R=0$ as defined in its square identity, so $DL_t=0$, $K=\rho b$ and
\[
                    \Delta_2 L_t=-2\rho k^2 t(1-t)b.
\]
Neither of the two spinors vanishes. The trace-free part of the Hessian can be prescribed at will. Indeed vary the third derivatives by
$\delta u_{\rho\rho\rho}=i a,\ \delta u_{\rho\rho z}=i c$
with $a,c$ real, keeping the lower jets fixed. The differentiated Helmholtz equation gives $\delta u_{\rho zz}=-i a$ and $\delta u_{zzz}=-i c$. The two brackets in N223 involving $v$ do not change to first derivative order because $v$ is purely imaginary and the variations are purely imaginary. The two involving $Y$ give the change
\[
              \delta{\rm Hess}\,L_t=
                   \rho(1-t)\begin{pmatrix}c&-a\\-a&-c\end{pmatrix}.
\]
Thus at fixed trace one can choose either definiteness of the allowed sign or indefiniteness. These are admissible local jets for the exact weighted meridian equation. We next check their global realization with pure radiation.

## 2. Density with all finite jet coordinates

Use as independent spatial coordinates the complex data
\[
       (\partial_z^p u)_{0\le p\le3},
             \qquad(\partial_\rho\partial_z^p u)_{0\le p\le2}
\]
at every selected point. They determine all derivatives up to order three by the equation, including all the choices of §1. Subtract the known plane data. Each source at $s$ has far amplitude $e^{-ikcs}$.

The complex span of the source data is dense in the direct product of the zonal $L^2$ amplitude space, these finite spatial coordinates, and the prescribed finite angular jet coordinates. Here is a proof. A continuous linear functional vanishing on that span gives, for every source parameter in the allowed interval, a sum equal to zero of three kinds of terms:
* linear combinations of the indicated spatial derivatives of the point kernel at the selected points;
* an exponential polynomial $\sum_{\beta}p_\beta(s)e^{-ikc_\beta s}$ with distinct prescribed real $c_\beta$ and finite-degree polynomials;
* an integral $\int_{-1}^1 g(c)e^{-ikcs}\,dc$ with $g\in L^2$, by the Hilbert space representation of the zonal functional.

The last two contributions are entire in $s$. Each spatial point has its own two nonreal singularities $s=z_i\pm i\rho_i$. Continue the relation from the interval toward these points, avoiding the other finitely many singularities. For total derivative order $h\ge1$ at that spatial point, the two available derivatives give at the highest singular power $R^{-2h-1}$, $R^2=\rho_i^2+(z_i-s)^2$, a common nonzero scalar times
\[
          (z_i-s)^h,\qquad \rho_i(z_i-s)^{h-1}.
\]
This follows by differentiating the $1/R$ term; all higher odd powers in the kernel expansion and all terms from differentiating numerators are less singular. Changing the continued square root multiplies the leading entries by the same sign. At the two endpoints the ratios are distinct, so both coefficients must vanish. Descend through the orders, finally eliminating the single undifferentiated term. Repeat at each point. The remaining entire relation holds on the whole real axis. The integral tends to zero there by approximation in $L^1$ by step functions. No nonzero such exponential polynomial tends to zero: divide by the highest power of $s$ as $s\to+\infty$ and average the squared modulus of its leading sum on $[1,S]$. The cross terms of distinct real frequencies tend to zero and the diagonal terms are the squared coefficient moduli. Descend in degree. Finally all polynomial moments of $g$ vanish by differentiating the remaining entire transform at zero, hence $g=0$ by polynomial density. The annihilator is trivial, giving density.

Adjoin any desired independent continuous moment coordinates of the far amplitude to the finite block. Density implies exact surjectivity onto that finite block, since its image is a complex linear subspace of finite dimension. More precisely, to approximate an $L^2$ target while matching its designated moments and arbitrary finite jets exactly, first approximate the product data and then correct the small finite-dimensional residual with a fixed linear right inverse whose basis outputs are finite source sums. The resulting $L^2$ correction tends to zero. The chosen target for this approximation does not have to satisfy pointwise jet conditions, since point evaluation was included independently of the $L^2$ coordinate.

## 3. Preserving the optical identity

Include $c=1$ among the exact angular values. Project $a_D$ orthogonally off the span of the optional moment tests to get a nonzero vector $g_0$. For arbitrarily small $\epsilon>0$, both target amplitudes $a_D\pm\epsilon g_0$ have the same specified moments as $a_D$, and their norms lie strictly on opposite sides of $\|a_D\|_2$. Approximate them separately with the **same** chosen spatial jets and the exact angular jets of $a_D$, retaining those strict inequalities. A real convex combination of the two finite source sums then has norm exactly $\|a_D\|_2$ by continuity. Its amplitude can be made as close as desired in $L^2$ to $a_D$. Its exact forward value and norm give $4\pi\Im a(1)=k\int |a|^2$. Thus the strict end monotonicity, the nonzero forward axial layer, and actual three-dimensional outgoing radiation coexist with the prescribed interior extrema and saddles in this auxiliary problem. The norm-preserving argument would fail for a moment span containing $a_D$, since the moment in the target direction and exact norm then force the full target by equality in Cauchy–Schwarz.

There is no conclusion that these fields possess even one complete physical zero wall. To use NTC31-degree as a proof for the original experiment one would still have to control these indices by the **complete** wall constraint or a comparably strong global condition.
