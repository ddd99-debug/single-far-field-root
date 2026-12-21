# From one analytic germ to an entire turn on the universal cover

Continue with (Sph1)–(Sph7) of sp5-circle. The following continuation argument is needed because a physical body given on a small spherical patch is not assumed to have any rotational collar. The argument on the universal cover alone does not give periodicity.

**Continuation claim.** Suppose $V$ is an analytic solution of (Sph3) near $(w,z,y)=(0,0,y_0)$, vanishing on the two indicated diameters, with $K>0$. Here $z=\bar w$ on the real slice, and independent complex variables are used for germs. For every finite $T$ there is $r_T>0$ for which this germ continues as a single analytic function in
$$
            |w|,|z|<r_T,\qquad |y-y_0|<T.
$$
It continues to satisfy the equation and both diameter conditions. The claim does not require a full circle of physical data.

It suffices to treat one parity at a time. Unless the germ vanishes identically we have $\alpha/\pi=p/q$ as in the circle proof. Use $w=r e^{i\phi}$, $z=r e^{-i\phi}$ in each homogeneous polynomial. Thus the angular coefficients at degree $l$ have frequencies $-l,-l+2,\ldots,l$. Put $E=r\partial_r$, $D=\tfrac14+\partial_y^2$, $L=b^2K^2$, and
$$
  V_0(r)=\frac{4D r^2}{(1-r^2)^2},\qquad
  W(r,\phi)=\frac{4L r^2}{(1-r e^{i\phi})^2(1-r e^{-i\phi})^2}.
$$
The equation is $(E^2+\partial_\phi^2+V_0+W)V=0$. We first use only formal series and scalar $D$. Each entry of every triangular matrix below involves finitely many coefficients and is polynomial in $D$.

## 1. Radial conjugation and bounds for large tangential derivatives

Let $C$ send $r^j$ to the regular series
$$
 R_j=r^j\sum_{a\ge0}c_{j,a}r^{2a},\qquad c_{j,0}=1,\qquad
        (E^2+V_0)R_j=j^2R_j .
$$
It is unit lower triangular in the ascending power basis, with
$$
          a(j+a)c_{j,a}=-D\sum_{h=1}^a h\,c_{j,a-h}.
$$
Write $B=C^{-1}rC$ for multiplication by $r$ in this basis, $A=C^{-1}EC$, $N=\operatorname{diag}(0,1,\ldots)$. We have
$$
          A^2+V_0(B)=N^2,\qquad [N^2,B]=2BA+B.                 \tag{R1}
$$
The latter is the conjugate of the commutator of $E^2+V_0$ with $r$. In particular $A_{jj}=j$, $B_{j+1,j}=1$, and $B$ is strictly lower triangular.

For any fixed $H>0$ and $l\ge1$, uniformly for scalar $|D|\le H l^2$,
$$
 \begin{split}
     |C_{lj}|+|(C^{-1})_{lj}|&\le C_H^l,\quad 0\le j\le l,\\
     \|[C^{-1}W C]_{lj}\|_{\phi,1}
                     &\le C_H^{l-j},\qquad j\le l-2 .           \tag{R2}
 \end{split}
$$
Here the angular norm is the sum of the absolute Fourier coefficients, and constants may also depend on the fixed problem. The second bound is zero in the sense that the entries vanish for $j=l-1,l$. Angular degree in that bound is $\le l-j-2$, and parity of the frequencies is that of $l-j$.

For the first bound, the corresponding recurrence for $R_{-l}$ with leading $r^{-l}$ is used only up to $a\le l/2$, far short of its singular step. For $l>0$,
$$
     (C^{-1})_{lj}=\frac{l+j}{2l}[r^{-j}]R_{-l}.               \tag{R3}
$$
Indeed the functional $[r^0]((Ef)R_{-l}-f ER_{-l})/(2l)$ has value one on $R_l$ and zero on $R_j$ for all smaller $j$. Apply $E$ to the Wronskian inside the coefficient: its constant term is zero, giving $(j^2-l^2)[r^0](R_j R_{-l})=0$ for $j\ne l$. To see vanishing of the **Wronskian itself** one must use the correct dual functional. In fact the product, not the Wronskian, already has the desired values, so the inverse formula we use is
$$
                    (C^{-1})_{lj}=[r^{-j}]R_{-l}.              \tag{R3a}
$$
