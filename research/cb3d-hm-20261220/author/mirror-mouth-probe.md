# Mixed edge. An oscillating shape test of the whole trace

Use the coordinates, $J,L,a,b,c$, and the expansion (NE3) of [mirror-mouth-edge.md](mirror-mouth-edge.md). Choose a bounded open subarc $I$ on which $C_0$ never vanishes, with closure in the expansion arc. We prove that (N4) of [mirror-mouth.md](mirror-mouth.md) cannot hold on any finite-codimensional subspace of $C_c^\infty(I;\mathbb C)$.

## 1. Source and choice of variations

Suppose such a subspace exists, of codimension $q<\infty$. Take $q+1$ smooth nonzero functions supported in disjoint smaller intervals in $I$. For each positive integer $n$ take a linear combination $A_n$ of them with complex coefficient vector of Euclidean norm one so that
$$
                   h_n(s)=e^{ins}A_n(s)
$$
belongs to the subspace. This is possible by dimension. Pass to a subsequence with $A_n\to A_0$ in all smooth norms and $A_0\not\equiv0$ by disjoint supports. Write $Z_n=Z_{h_n}$ in (N4). On the tube the commutator there is exactly
$$
 F_n=LZ_n=(a h_n''+b h_n')U_y+2a h_n' U_{sy}
          -h_n(c_y U_y+a_y U_{ss}+b_y U_s).
 \tag{NP1}
$$
The primes are arclength derivatives. In particular there is just one term of order $n^2$. The source and all fixed tangential derivatives are in $L^2$ by edge §1. We have $\|Z_n\|_{H^1}\le C(1+n)^m$ from (N4), for a fixed $m$.

The mixed conditions for $Z_n$ and (NP1) give $(Z_n)_s\in H^1$ on a smaller tube by the tangential estimate in edge §1. Since $(Z_n)_x\in H^1$, (NP1) gives $(Z_n)_{yy}\in L^2$. Thus for each $n$ this field is locally $H^2$ up to the edge. In particular it has zero corner value in almost every normal section, by its Dirichlet trace. These latter regularity statements will be used only with $n$ fixed.

## 2. A mixed dual solution to arbitrary order

Fix a smooth complex test $\eta$ supported in $I$, to be chosen in §4. Use fast coordinates $X=nx,\ Y=ny$, $R=nr$ and the same $\theta$. Put $\nu=1/3$ and
$$
 \begin{aligned}
 \psi_0(s,X,Y)&=\eta(s)\,K_\nu(R)\sin(\nu\theta),\\
 K_\nu(R)&=\int_0^\infty e^{-R\cosh t}\cosh(\nu t)\,dt .
 \end{aligned}
$$
This $K_\nu$ is a scalar modified Bessel function, separate from the aperture operator. It is positive and solves $R^2 K''+R K'-(R^2+\nu^2)K=0$, by two integrations by parts in $t$. It is $O(R^{-\nu})$ with derivative $O(R^{-1-\nu})$ near zero by the substitution $v=Re^t$. Both decay exponentially at infinity by the integral formula. Thus $\psi_0$ satisfies $(\Delta_{X,Y}-1)\psi_0=0$ off the edge, Dirichlet on $\theta=0$ and Neumann on $\theta=\omega$. It is square integrable.

For any fixed integer $N\ge1$ we construct a test
$$
 \Psi_n(s,x,y)=e^{-ins}\chi(r)\sum_{j=0}^N n^{-j}\psi_j(s,nx,ny),
 \qquad       \|L\Psi_n\|_{L^2}\le C_N n^{-N}.
 \tag{NP2}
$$
The residual is understood in the open sector with the mixed conditions away from the edge. The cutoff $\chi$ equals one near zero and is supported in a small fixed transverse tube. All functions are supported in $s$ within $\operatorname{supp}\eta$. For $j\ge1$ the profiles and all fixed $s$ derivatives lie in $H^1(\mathcal C)$ with a positive exponential weight in $R$. They obey the homogeneous mixed conditions weakly. The order $N$ may depend on the solution.

Here are the construction and the estimates. Acting on $e^{-ins}\psi(s,nx,ny)$, removing the oscillation and dividing by $n^2$ gives
$$
 \begin{split}
 \mathscr L^{(n)}={}&\Delta_{X,Y}-a
 +n^{-1}\big(c\partial_Y-2ia\partial_s-ib\big)\\
 &+n^{-2}\big(a\partial_s^2+b\partial_s+k^2\big),
 \end{split}
$$
where the coefficients are at $(s,Y/n)$. Taylor expansion in $Y/n$ gives $\mathscr L_0=\Delta_{X,Y}-1$ at order zero, and operators $\mathscr L_j$ multiplying $n^{-j}$ at higher orders. Their coefficients are polynomials in $Y$ smooth in $s$. The only fast derivative in them is $\partial_Y$, with coefficient proportional to $Y^{j-1}$ at order $j\ge1$. For $1\le j\le N$ solve on the infinite sector
$$
             (-\Delta_{X,Y}+1)\psi_j
                  =\sum_{\ell=1}^j \mathscr L_\ell\psi_{j-\ell}.
 \tag{NP3}
$$
Use the energy space with zero Dirichlet trace on the first ray and natural Neumann condition on the other. In the first forcing term involving $\partial_Y\psi_0$ the singularity is $O(R^{-4/3})$ and belongs locally to $L^{4/3}$ in the two fast variables. All terms involving $\psi_0$ are in $L^{4/3}+L^2$ with exponential decay. This space acts on $H^1$ by the two-dimensional $L^4$ embedding on this Lipschitz sector. Coercivity gives the solution. Exponential bounds follow by testing with the solution times $e^{2\delta\min(R,T)}$ for sufficiently small $\delta>0$. On completing the gradient square, the cost from the weight is at most $\delta^2$ times the weighted squared $L^2$ norm. The weighted forcing pairs with the weighted $H^1$ norm, giving a bound independent of $T$. The same argument inductively applies to each new term, using a smaller positive weight when multiplying by polynomials in $Y$. Differentiation in $s$ only differentiates the data since the sector inverse is fixed. This proves the asserted bounds for all profiles and their support property.

The terms through $n^{-N}$ cancel in the scaled equation. For clarity, on the support of the cutoff, the remainder on $\psi_0$ is bounded by $C n^{-N-1}$ times polynomially weighted versions of $\psi_0$, its first two $s$ derivatives, and $|Y|^N\partial_Y\psi_0$. These functions are in $L^2$, including the fast derivative since $N\ge1$. On $n^{-j}\psi_j$ for $j\ge1$ expand through order $N-j$. The remainders again cost $O(n^{-N-1})$ in the scaled $L^2$ norm by the exponential bounds, including the cases of no expansion of already higher-order terms. All coefficient bounds follow from Taylor's formula on the fixed tube. Fast second derivatives are used only in $\mathscr L_0$ and cancel by (NP3). Differentiating $\chi$ adds exponentially small terms in the original equation. Returning to the original coordinates costs $n^2$ in the operator and gains $n^{-1}$ in the $L^2$ norm. The volume density $J$ is bounded above and below. This proves (NP2).

## 3. Green pairing and absence of an edge term

Use the complex bilinear Green identity with volume $J\,dx\,dy\,ds$. We claim
$$
        \int \Psi_n F_n J=\int Z_n L\Psi_n J
                         =O(n^{m-N}).                             \tag{NP4}
$$
The mixed conditions cancel both boundary terms away from the edge. To check the singularity, insert a cutoff zero at $r<\delta$ and one at $r>2\delta$ in the two weak tests, and then subtract. The error is bounded by a constant times
$$
 \delta^{-1}\int_{\delta<r<2\delta}
        (|Z_n||\nabla\Psi_n|+|\Psi_n||\nabla Z_n|)\,dx\,dy\,ds .
$$
Hold $n$ fixed during this limit. The $L^2_s H^2_{x,y}$ bound and the zero corner values give $|Z_n|\le C_n(s)r^{1/2}$ with $C_n\in L^2_s$, while $\nabla Z_n$ is bounded in $L^2_s L^4_{x,y}$ by the $H^2$ bound. The leading test and its gradient cost $O_n(r^{-1/3})$ and $O_n(r^{-4/3})$. Thus the two errors from that test are both $O_n(\delta^{1/6})$, by integration and Hölder. In the remaining terms use $L^2$ for the test gradient and $L^2_s L^8_{x,y}$ for the test itself. These give positive powers of $\delta$ as well. The cutoff therefore gives no edge source. The volume products converge by $L^2$ integrability, proving the equality in (NP4). The bound follows by (NP2).

## 4. Leading moment

In scaled variables the leading derivative from (NE3) is
$$
 n^{\lambda-1} U_y(s,X/n,Y/n)\ \longrightarrow
          \lambda C_0(s)R^{\lambda-1}\cos((\lambda-1)\theta).
 \tag{NP5}
$$
This holds in $L^2(ds\,R\,dR\,d\theta)$ with any fixed decaying exponential weight in $R$ and with any fixed number of $s$ derivatives, on the support arc of the test, with the original field cut off in the fixed tube. In fact the derivative of the remainder costs $r^{-1}$ times its $\tau,\theta$ derivatives. Making the substitution $R=nr$ in its weighted squared norm gives a bound by
$$
 C n^{2\lambda}\int e^{-\delta n r}
       (|\partial_\tau U_{\rm rem}|^2+|\partial_\theta U_{\rm rem}|^2)
                                    \,d\tau\,d\theta\,ds
               \le C' n^{2(\lambda-d_1)}.
$$
Here $d_1>\lambda$ is from (NE3), and the last inequality uses $\sup_{r>0} e^{-\delta n r}r^{2d_1}=O(n^{-2d_1})$. The corresponding estimate for $U$ itself uses the scaling $n^\lambda$ and an extra bounded factor $R^2$ in the squared norm after slightly decreasing $\delta$. The leading power is differentiated by $\partial_y=\sin\theta\,\partial_r+r^{-1}\cos\theta\,\partial_\theta$, giving precisely (NP5).

Multiply the first integral in (NP4) by $n^{\lambda-1}$ and use (NP1). The volume factor $n^{-2}$ in the normal variables cancels $n^2$ from the leading term $-n^2 e^{ins} a A_n U_y$. Every other term tends to zero by (NP5) and the corresponding estimate for $U$, since the remaining terms have at most one power of $n$ and fixed tangential derivatives. All $\psi_j$ with $j\ge1$ give vanishing contributions by their additional $n^{-j}$ factors and exponential bounds. The product $aJ$ tends to one, with the error bounded by $C R/n$ in the tube. Choose the decaying weight in (NP5) sufficiently small to use the exponentially weighted norms of the profiles in Cauchy's inequality. The limit is
$$
 -\lambda\left(\int_I \eta(s) A_0(s) C_0(s)\,ds\right)
          \left(\int_0^\infty R^\lambda K_{1/3}(R)\,dR\right)
          \left(\int_0^\omega \sin(\theta/3)
                               \cos((\lambda-1)\theta)\,d\theta\right).
 \tag{NP6}
$$
The first factor in parentheses can be made nonzero by the choice of $\eta$ since $C_0 A_0$ is not identically zero. The second is finite and strictly positive. In the third, $\lambda=(2j+1)/3$ with $j\ge1$. Thus $(\lambda-1)\omega=(j-1)\pi$, and product-to-sum gives
$$
 \int_0^\omega \sin(\theta/3)\cos((\lambda-1)\theta)\,d\theta
            =\frac{1/3}{(1/3)^2-(\lambda-1)^2}\ne0 .
$$
This includes the degree one term without a separate nonvanishing assumption on the regular edge derivative. Taking $N>m+\lambda$ in (NP4) forces the limit to be zero instead. This contradiction proves the required infinite rank.
