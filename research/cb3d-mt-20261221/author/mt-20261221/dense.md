# Denser genuine pairs from a sector estimate in the dual frequency

Assume the geometry, exact physical problem, pressure, chart and normalized test conventions of kelvin.md and lattice.md. We make a change allowing **any fixed**
$$
                    1<\sigma<2,\qquad \beta=\sigma/(\sigma-1)>2.
$$
Keep also any fixed $\lambda>1$ in the wall bound. We will achieve a count $C_m H_1^{\sigma/3}$ in place of (L1), for all sufficiently large $H_1$ in every fixed direction, simultaneously with the other constraints. The material can depend on $\sigma$. Everything below is uniform in the number of tests, in all sufficiently small scales $r>0$ and in the auxiliary finite parameter box. The actual $r$ in the constructed body is a single fixed number.

## 1. Paired interpolation on the compressed lattice

In lattice.md §1 replace $i$ as target for $z_i^-$ by $i^{1/\sigma}$, with the same choice of $m_i$ and rounding. Thus
$$
 z_i^\pm=c_{m_i}\rho_i^\pm,\qquad
 \left| (z_i^\pm)^\sigma-i\right|\le C r^3 i^{2-3/\sigma}
$$
if one uses only $2^{m_i}\le i$. We need a better progression bound. Accordingly, in this chapter **replace the assignment** by
$$
 m_i=\begin{cases}
 \operatorname{ord}_2(i),&2^{\operatorname{ord}_2(i)}\le i^{1/4},\\
 0,&\text{otherwise}.
 \end{cases}                                                       \tag{D1}
$$
For fixed $m$, all sufficiently large indices with $\operatorname{ord}_2(i)=m$ still have that assignment. Now
$$
 |w_i^\pm-i|\le C r^3 i^{5/4-3/\sigma},\qquad
 w_i^\pm=(z_i^\pm)^\sigma,\qquad
 \Delta_i=\rho_i^+-\rho_i^-\asymp r^3 i^{-2/\sigma}.               \tag{D2}
$$
Indeed the ideal index is comparable to $i^{3/\sigma}/r^3$, and the progression changes it by at most $2^{m_i}$. Since $5/4-3/\sigma<-1/4$, the centers in the $w$ coordinate are uniformly close to the positive integers. The pairs are distinct by the same progression argument. Among $i\le c(r H_1^{1/3})^\sigma$ each fixed $m$ occurs at least a positive fraction of the time. This proves the count, while the sums of $(\rho_i^-)^{-\sigma}$ diverge in every direction and all higher powers are summable, even over the entire list. As before, take $i_0$ large and $r$ small so the list follows the fixed prefix. The second-power sum still converges.

We use the same functions $Q_d$ of (L3) and the same real tests (L2). Formula (L5) still holds **with $i$ in the exponential**, so its cost is now $\exp(C\rho_i^\sigma)$ where $\rho_i=\rho_i^-$. Here are the details of the change to the dual construction. Keep the functions $\phi$ and $W$ of lattice.md §3 and use
$$
 g(z)=e^{-A z^\sigma} B(z^\sigma)\sum_{j\ge i_0}
       \frac{\alpha_j+\delta_j(z^\sigma-w_j^-)}
                          {(z^\sigma-w_j^-)(z^\sigma-w_j^+)},\quad
 B(w)=\sin^2(\pi w)\prod_{j\ge i_0}
           \frac{(w-w_j^-)(w-w_j^+)}{(w-j)^2}.
$$
Use the principal power on $|\arg z|\le\pi/4$. The product estimates there in variable $w$ only need a uniformly bounded sum of $j^{-\epsilon}/|w-j|$ away from the disks, for some $\epsilon>0$. This follows by splitting into $j<|w|/2$, $j>2|w|$, and comparable indices where one uses $C |w|^{-\epsilon}\log(e+|w|)$ for large $|w|$. The finitely small values are harmless. Thus the estimates for $B$, $B_i$ with the two factors divided out and the meromorphic sum in (L10) apply in $w$. Since $\cos(\sigma\pi/4)>0$, for sufficiently large fixed $A$ the bound is $C\|b\|_*\exp(-c|z|^\sigma)$ on this sector, with a finite limit at zero.

This sector suffices for the spherical mean defining $W$: use the power series for $|x|<t$ and continuity for $|x|\le t$. The decay in (L6) in the real variable $s$ survives the exponential growth in $|x|$ since $\sigma>1$. The odd extension at the quadrant boundary and the polynomial annihilation are unchanged. For the normalized division now use the disk $|w-i|\le1/4$ and difference quotients in $w$. In (L8) the change $z\mapsto z/v'$ acts by $w\mapsto w/(v')^\sigma$. The ratio of $\phi$ is bounded by $C\exp[C|z|(1/v'-1)]$ as before. Also $|\Im w|\le1/4$ so the growth in (L10) before multiplication by the exponential is at most $C\|b\|_* \exp[2\pi|\Im w|/(v')^\sigma]$. After normalization, the integral thus costs at most
$$
 C r^2 i^{-2/\sigma}\|b\|_*
        \int_0^1 (v')^{-3/2}\exp[-c i((v')^{-\sigma}-1)]\,dv'
 \le C r^2 i^{-2/\sigma}\|b\|_* .
$$
It is holomorphic on the disk, so this bounds the difference quotient with enlarged constant. The operator norm is $O(r^2)$ since $i^{1-2/\sigma}\le1$. The target functions are $1$ and $(w^{1/\sigma}-z_i^-)/c_{m_i}$ on the paired disk before division, so the target cost is still at most $C e^{C_0 i}$. This proves (L5) for the new list. Alone, it would not suffice to sum (L11) over large radii.

## 2. The test space and two exceptional moments

Let $q$ be any finite combination (L4), now with $q_{\rm pol}$ in the polynomial test space of kelvin.md §3 **enlarged through degree two**. Thus degrees $k=0,1,2$ are unrestricted. For higher $k$, $D_{k+1}$ is odd in $a$ and is orthogonal to odd-in-$a$ harmonics invariant under swapping $a,u$. In the estimates to follow put
$$
 T_y=(1+|y|)^{\sigma-1},\quad
 v_*(y)=(1+|y|)^{(B-3)/2}(|y_1|+T_y^{-1})^2e^{-\Psi(|y|)},\quad
 \|q\|_*=\|v_* q\|_2.
$$
Here $y=(y_1,y_2)$ is on the inverted real plane, and the star norm for functions is distinguished from the earlier sequence norm. Normalize $\|q\|_*\le1$. Then (L5) with right side $Ce^{C_0 i}$ holds directly: in its proof the dual $h$ decays like $\exp(-c|u|^\sigma-c|s|/\log^{\lambda_0}(e+|s|))$, so $\|h/v_*\|_2\le C C_g$ as well. The sum representation is unique by (L5).

We record a fact for other duals. If a bounded harmonic $W$ on $a,u>0$ is antisymmetric under swapping $a,u$, extends continuously to the two faces and decays there and in the quadrant faster than every power, put $h(u,s)=W|_{a=0}$ for $u>0$ with odd extension as before. Then $h$ integrates to zero against every test polynomial except possibly its terms proportional to $u$ and $us$. For this assertion it suffices that $W$ is smooth off the edge up to each face with rapidly decaying first derivatives at infinity, and bounded with bounded first derivatives near the edge. These latter properties hold in all uses below.

Indeed even powers of $u$ give zero. The odd-in-$u$ part of the test harmonic is odd in both variables. In the constrained degrees it is antisymmetric under their interchange, since projection onto the symmetric part produces exactly an invariant odd-in-$a$ harmonic. Green's identity on the quadrant with this harmonic gives zero boundary pairing: both traces of the polynomial are zero, and the two normal derivative terms against $W$ are equal by antisymmetry of both functions. Truncation at infinity is justified by rapid decay and a shrinking edge tube gives no extra term by bounded first derivatives. This proves the assertion about $h$, since the full-plane pairing with the specified normal derivative is twice the positive-side one.

The two exceptional coefficients of $q_{\rm pol}$ are bounded uniformly. To see this take a real entire $\phi_0$ with nonzero integral, the decay and exponential-type bound (L6), and finite first moment. For instance take the square of a real inverse transform of an even compact frequency cutoff of the type in (K1), with the faster decay exponent $\lambda_0$. Use it and a translate by one as seam functions in the spherical mean construction with
$$
                    g_0(z)=\exp(-A_0 z-D_0 z^\sigma).
$$
Here $D_0$ will first be fixed sufficiently large, then $A_0$ sufficiently large. This gives the stated regularity and decay, including first derivatives: the power derivative is bounded near the origin and in the sector away from it the differentiated factors cost only polynomial losses, or one uses (L6) on slightly enlarged strips. The two resulting $u$ moments coincide and are nonzero. Indeed after integration in $s$ the factor is just $\int\phi_0$ by shifting the line, and the remaining integral is a nonzero constant times
$$
        \int_0^\infty t^2\,\frac12\int_{-1}^1
                      g_0(t+i t b)\,db\,dt .
$$
After multiplication by $A_0^3$ the limit is $\int_0^\infty t e^{-t}\sin t\,dt=1/2$ by scaling and domination. Translating in $s$ changes the $us$ moment by the common $u$ moment. Thus the two by two matrix is invertible.

Against each such $h$, the contribution of the $Q$ terms of (L4) is bounded independently of the list. Formula (L8) before factoring out $\phi$ remains valid without a nonvanishing assumption. The value of the pairing and its $\rho$ derivative are bounded by $C(1+\rho)^C e^{-cD_0\rho^\sigma}$, by the same integral along $\rho/v'\ge\rho$ and the differentiated factors. Here $c>0$ is independent of $D_0,A_0$ by $c_m\ge\cos(\pi/12)$ and the positive real radial argument. Take $D_0$ large enough for (L5), using the paired sums and differences as in §4 of lattice.md. Since $\|h/v_*\|_2$ is finite, the moment matrix proves the claimed coefficient bound.

## 3. A uniform analytic estimate for a smoothed Fourier transform

Use Fourier phase $-i(ku+l s)$ and let $F(k,l)$ be the Fourier transform of the finite $Q$ sum in (L4). In formulas for complex $k$ extend the multiplier in (L11) with $D(k,l)=\sqrt{k^2+l^2}$ on the branch of positive real part (this symbol is local to the present argument). More precisely the multiplier before (L3) is
$$
 \rho^3\frac{D(k,l)-ik}{\sqrt2}
        \exp[-a_m\rho D(k,l)-i\rho(a_m k+s_m l)].                 \tag{D3}
$$
This is the result of the source derivative in the direction $e_x=(-1,1,0)/\sqrt2$. The continuation and differentiation in $\rho$ of (L3) are on regions of absolute convergence.

Fix a nonnegative smooth cutoff $\chi$ supported on $[-1,1]$ of integral one, positive near zero, with
$$
        \|\chi^{(j)}\|_\infty
              \le C^{j+1}j!\log^{\lambda_0 j}(e+j).
$$
Use the convolution construction of kelvin.md §1 with the exponent $\lambda_0$. For real $L$, fixed real $y=(y_1,y_2)$, put
$$
 \mathcal A(z)=\int_{\mathbb R^2}\chi(b)\chi(d)
        e^{i(b y_1+d y_2)} F(z+b,L+d)\,db\,dd.                    \tag{D4}
$$
We will work in either of the two closed regions
$$
 \begin{array}{ll}
 -\vartheta\le\arg z\le0,\quad |z|\ge T_0,\qquad
             \pi/\beta<\vartheta<\pi/2 , &\text{all }L,\\
 \Im z\le0,\quad |z|\le |L|/2,\qquad |L|\ge T_0 .&
 \end{array}                                                       \tag{D5}
$$
Here $T_0$ is a sufficiently large fixed constant. Set $T=|z|+|L|$. In both regions $D(z+b,L+d)$ has real part at least $cT$ and modulus at most $CT$, also in small fixed complex neighborhoods of the real $b,d$ square. For the first region use $\Re\sqrt{k^2+l^2}\ge\Re k$ for $\Re k>0$ and real $l$, and separately $|l|\ge2|k|$. For the second use the dominance of $|l|$, with a fixed margin for the unit translations. Perturbation in $b,d$ follows by the derivative formulas or a uniform scaled separation from the branch locus. With **real** $b,d$ the multiplier (D3), its $\rho$ derivative and the transformed (L3) thus have absolute values at most $C e^{-c T\rho}$ since $\Im z\le0$. All such estimates hold for $T_0$ large, $\rho\ge1$; the same convergence extends locally to open neighborhoods where the strict decay persists.

The estimate that uses cancellation between the different radii is
$$
                |\mathcal A(z)|\le M_y
                     :=C(1+|y|)^C e^{\Psi(|y|)} .                 \tag{D6}
$$
Indeed on the quadrant $a,u>0$ take the harmonic function
$$
 V(a,u,s)=\int \chi(b)\chi(d)e^{i(b y_1+d y_2)}
      e^{-aD(z+b,L+d)-i(z+b)u-i(L+d)s}\,db\,dd.
$$
Use $W=V(a,u,s)-V(u,a,s)$ and its odd boundary extension $h$ as in §2. The same quadrant uniqueness argument of lattice.md §3.2 gives
$$
         \int h Q_\rho^0=\rho^3(\partial_x V)(\rho e_m)
$$
since $2\partial_x V=\partial_x W$ on the diagonal. Thus $\mathcal A$ is precisely the integral of $h$ against the $Q$ part, including (L3).

To bound the functional, write $\Phi_0(R)=R/\log^{\lambda_0}(e+R)$. On the first face $a=0,\ u>0$, $V$ is bounded by
$$
 C e^{-c\Phi_0(|u-y_1|)-c\Phi_0(|s-y_2|)} .
$$
On the other face, for $V(u,0,s)$ the bound is
$$
 C e^{-cu} e^{-c\Phi_0(|s-y_2|)} .
$$
In fact the factor $e^{-aD}$ is bounded by $e^{-ca}$ on the fixed complex neighborhoods of $b,d$. Multiplying the cutoffs by this factor preserves their derivative estimates with this exponential factor and enlarged constants by Cauchy and Leibniz. Integrate by parts in $b,d$, optimizing derivative orders as in (K1). This also proves rapid decay throughout the quadrant including first derivatives at fixed $z,L$, with the extra factors $D,k,l$ bounded for fixed parameters. The same arguments hold with $y$ complex at distance at most a fixed constant from the real plane, using the real parts in the spatial bounds and including bounded exponential factors in the cutoff. Subadditivity of $\Phi$, $\lambda_0<\lambda$ and polynomial losses from $1/v_*$ give $\|h/v_*\|_2\le M_y$ with enlarged constants. Pair with $q$ and subtract the two bounded exceptional polynomial moments as proved in §2. This proves (D6).

