# Compulsory cost on the disappearing piece of the actual wall

HM author theorem. This estimates the defect in the continuous-source construction of window.md. It is independent of the location, order or norm of any auxiliary sources. In particular it applies to solutions defined only in the **genuine individual exterior** with the specified incoming column. We do not use estimates on a manufactured interior field.

Fix the smooth obstacle there, its analytic patch about $P_0$, the odd rotation order $N$ and the missing character $l$. Let $\mathcal B\Subset H$ be a fixed open ball centered at zero. Set
$$
        \mathcal P w(X)=N^{-1}\sum_{j=0}^{N-1}
                       e^{-2\pi i lj/N} w(S^jX).
$$
Suppose $U=e^{iz}+$ an outgoing field solves Helmholtz on $G_A$ and is smooth to the wall. Denote its actual trace by $g$. There are constants $c>0$, $0<\delta_*,\epsilon_*<1$ such that
$$
 \|\mathcal P U\|_{L^2(\mathcal B)}
      +\|g\|_{L^1(\partial A\setminus D_\delta)}\le\epsilon,\qquad
 0<\delta<\delta_*,\quad 0<\epsilon<\epsilon_*
$$
implies
$$
      \boxed{\displaystyle
          \|g\|_{L^1(D_\delta)}
            \ \ge\ \exp\!\left(c\,\log(1/\delta)\log(1/\epsilon)\right).} \tag{W3}
$$
In particular the cost exceeds every fixed inverse power of the window size if the tested error tends to zero. The hypotheses hold with a fixed geometric multiple of the error in window.md. The conclusion also bounds the $L^1$ density cost from below up to fixed factors for (W1), because the sources stay uniformly away from the wall. The smallness requirement on $\mathcal P U$ can be replaced by closeness to any member of the full even hidden eigenspace there, with no bound on that member's norm. No bound on $U$ in a far shell is required.

## 1. A fixed local estimate for the true Poisson operator

Use analytic coordinates $y$ on $\partial A$ centered at $P_0$. Write $K(X,y)$ for the outgoing exterior Dirichlet Poisson kernel in the sense
$$
 U(X)=U_A(X)+\int_{\partial A} K(X,Y)g(Y)\,dS_Y,\qquad K(X,y)=K(X,Y(y)).
$$
It is minus the outward $G_A$ conormal in the second variable of the outgoing Dirichlet Green function for $-(\Delta+1)$. The formula follows by bilinear Green and outgoing uniqueness. Equivalently start with the free fundamental solution minus its outgoing boundary correction. On disjoint source and observation charts the kernel and its derivatives of fixed order up to smooth boundaries are bounded. In the analytic chart at the source the coefficients
$$
 K_\alpha(X)=[y^\alpha] K(X,y)
$$
are bounded by $C^{|\alpha|+1}$ in $C^1$ on each fixed compact observation portion staying away from the source center. The Taylor series converges there for a fixed positive radius. Near a compact part of the **analytic wall away from $P_0$**, these coefficients have the same bounds in a fixed extended collar across the wall and are Helmholtz solutions there.

Here are details for these uniformity statements. Test $K(\cdot,Y)$ against arbitrary $L^2$ loads in a fixed bounded fluid portion separated from the source patch. The result is the normal derivative, up to sign, of the zero-wall outgoing solution with that load, by bilinear Green. The energy is bounded by a constant times the load norm on fixed balls by exterior Fredholm theory as in joint.md. Local boundary regularity gives bounds for every fixed jet in the homogeneous patch. On an analytic patch the conormal is bounded in a fixed complex chart with norm controlled by this same local energy. One elementary proof flattens the wall analytically on a half-ball and uses shifts $s'\mapsto s'+b\chi(s',s_3)$ of its two tangential variables, with a smooth cutoff identical to one on a smaller half-ball and zero near the outer hemisphere. The small-ball zero-Dirichlet variational operator is invertible by Poincaré. The pulled-back coefficients (including the Jacobian) are holomorphic in the complex shift $b$ in $L^\infty$ on a fixed disk by the analytic chart. Keep the original field as a lifting of the boundary values, solve for the zero-trace correction by a Neumann series. For small real $b$ this gives the actual shifted field. Thus the tangential shifts are holomorphic in $H^1$, with norm bounded by the initial energy. On a still smaller patch local Dirichlet estimates give the same assertion in each fixed higher Sobolev norm, using bounded fixed derivatives of the coefficients, uniform ellipticity close to the unshifted real operator, and for example Cauchy integrals in the weak norm followed by the high-norm bounds. Hence the conormal on the wall has analytic bounds. Together with zero value these give continuation and the same size bound in a fixed collar by the analytic Cauchy problem. Quantitatively, the Cauchy–Kowalevski majorant on a smaller disk uses only the analytic coefficient bounds, a lower bound on the principal normal coefficient and the data bound normalized to one. On the fluid side the continuation agrees by Cauchy uniqueness.

Duality with the separated loads therefore gives the analytic bounds and series in the source variable in local observation $L^2$. For these Taylor coefficients the equation and zero trace on separated observation patches follow by taking smooth approximate point data and their differences in the source patch, using the local $L^2$ convergence and the homogeneous boundary estimates. Interior and smooth boundary regularity in observation then give the $C^1$ estimates. Apply the preceding collar argument on compact analytic observation patches away from $P_0$. This proves the stated bounds with constants independent of the degree. The outgoing property of each coefficient follows by convergence of Cauchy data on a fixed sphere and exterior representation.

## 2. A finite array at the wall cannot hide on the ball

Take arbitrary complex coefficients for $|\alpha|\le q$ and put
$$
    V=U_A+\sum_{|\alpha|\le q} d_\alpha K_\alpha,\qquad
    D=1+\sum |d_\alpha|.
$$
We claim
$$
                       \|\mathcal P V\|_{L^2(\mathcal B)}
                                      \ge C^{-q-1}.               \tag{W4}
$$
A direct continuation estimate on $\mathcal P V$ alone would leave $D$ uncontrolled. We use the distinct rotated locations of the point sources.

Choose a small ball about $P_0$ meeting only the analytic patch of the true wall. On it, the analytic solution $W_\alpha$ with Cauchy data $0,y^\alpha$ in the outward $G_A$ normal exists with $C^1$ bound $C^{q+1}$ on a smaller fixed ball. This follows by the same normalized Cauchy estimate since monomials are bounded by $C^{q+1}$ on a fixed complex disk. Let $S_0$ be the fluid spherical cap about $P_0$ of a fixed sufficiently small radius in that ball. Green with $W_\alpha$ gives
$$
 |d_\alpha|
    =\left|\int_{S_0}
             (V\partial_\nu W_\alpha-W_\alpha\partial_\nu V)\right| . \tag{W5}
$$
Indeed the identity for the Poisson kernel in place of $V$ has right side before taking absolute values equal to $\pm y^\alpha$ for a source point $Y(y)$ near zero. First check this for smooth Dirichlet data supported in the small chart using the local Green formula. It then holds for the kernel by smoothness on the separated cap. Extract Taylor coefficients. The entire $U_A$ contributes zero.

There is a geometric issue in using (W5) with only the character observed. We impose here that **the rotated cap about $P_0$ stays in the own fluid for all nonidentity rotations**, and the fluid side of $S_0$ is connected in (C1) to $\mathcal B$. This is obtained on the very body of window.md by a fixed choice in its negative interpolation as follows.

Use §8 there. For $j\ne0$ the point $S^jP_0$ lies strictly below the graph, so a whole fixed ball about it lies in the open fluid. For the small ball about $P_0$ the intersection (C1) is just $G_A$ there, and small negative vertical rays connect the fluid portion to the free end, hence to $\mathcal B$. In this ball write
$$
                        N\mathcal P V=V+R ,
$$
where $R$ is a regular Helmholtz solution on the **full** ball, coming from the other rotations. It has bound $C^{q+1}D$ there by §1, and is not assumed to vanish on the wall.

Set $h=\|\mathcal P V\|_{L^2(\mathcal B)}$ and assume $h\le1$. Propagate from $\mathcal B$ in the clear intersection by a fixed chain of interior balls to a neighborhood of the cap, including its edge using the fixed extended collars of §1. At every step the solution bound on slightly larger balls is at most $C^{q+1}D$. Thus
$$
           \|\mathcal P V\|_{C^1(\bar S_0)}
             \le C^{q+1}D^{1-\theta}h^\theta
$$
for fixed $\theta>0$ by the harmonic lift and interior estimate in characters.md. The same bound holds on some open patch of the wall adjoining the cap edge, away from the center point. On that patch $R=N\mathcal P V$ by the homogeneous trace of $V$. The analytic function $R(Y(y))$ has a complex-neighborhood bound $C^{q+1}D$ throughout the small wall disk by interior analytic estimates and the analytic chart.

Hence, decreasing $\theta>0$, the bound $C^{q+1}D^{1-\theta}h^\theta$ holds for $R$ on the entire wall disk. For an explicit propagation, restrict to real lines in the $y$ coordinates starting at the center of the observed open patch. A fixed segment there has the smaller bound. On a fixed complex disk cut along a shorter such segment, harmonic measure of the segment has a positive lower bound on any fixed smaller disk touching the segment. The two-constants estimate followed by finitely many overlapping disks gives the asserted bound uniformly on real rays across the small wall disk.

Use (W5) with $V=N\mathcal P V-R$. For $R$ the spherical integral equals up to sign the integral of $R y^\alpha$ on the whole local wall disk by ordinary Green. Both contributions are consequently bounded by $C^{q+1}D^{1-\theta}h^\theta$. Summing, absorbing the polynomial number of terms, gives
$$
                  D\le 1+C^{q+1}D^{1-\theta}h^\theta,
                 \qquad D\le C_1^{q+1}.
$$
Without controlling the regular rotated trace, the second term in this flux measurement would not have been estimated.

Finally the clear component from $\mathcal B$ reaches a fixed full sphere beyond the body. The same fixed-ball continuation gives Cauchy data on that sphere bounded by $C_2^{q+1} h^{\theta'}$ with $\theta'>0$. Yet the incident part of $\mathcal P V$ is the fixed sum $\mathcal P p$ of distinct rotated unit planes, nonzero by mean square. Some fixed spherical harmonic of this entire solution has nonzero regular Bessel coefficient. On the enclosing sphere that coefficient contributes half its value to the incoming Hankel coefficient, and all other contributions to this mode of $\mathcal P V$ are outgoing. The corresponding Wronskian test is bounded on the Cauchy data and has this fixed nonzero value. This proves (W4), independently of $D$ and $q$.

## 3. From an actual window to the finite array

Apply the full wall representation of §1 to $U$ on $\mathcal B$. The exterior part of the window complement contributes at most $C\epsilon$ by smoothness on separated sets. Take
$$
                 d_\alpha=\int_{D_\delta} y^\alpha g\,dS .
$$
Taylor expansion on the small disk gives
$$
 C_0^{-q-1}\le\|\mathcal P V\|_{L^2(\mathcal B)}
      \le C_1\epsilon + (C_2\delta)^{q+1}\|g\|_{L^1(D_\delta)}.
$$

Indeed the ball is rotation-invariant; take all its images at once. The Taylor remainder uses the uniform geometric bound in §1. Increase $C_0>1$ if necessary. Choose $q$ equal to the integer part of $\log(1/\epsilon)/(2\log C_0)$. The first term of the right side absorbs at most half the left for small $\epsilon$. Taking $\delta_*$ small enough that $\log(1/(C_0 C_2\delta))\ge\tfrac12\log(1/\delta)$ gives (W3) with a smaller positive constant.

In particular moving the other face of the solid cannot be justified simply by ignoring the aperture cost of this defect. Equation (W3) concerns the **fixed real wall** in this experiment. It supplies neither a bound for all further deformations nor a construction of a new real wall through the window.
