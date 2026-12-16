# NRA52-3. Independent steep profiles from an actual outgoing solution with the prescribed plane

This is a countertest to using the radiation condition and leading angular pressure profiles without exact incidences. It is **not** a counterexample to N. We impose no Dirichlet walls. The field is an actual homogeneous Helmholtz solution outside a fixed ball with sole incident plane $e^{ikz}$ and outgoing remainder, and the other sign is its true conjugate on real observations. The test therefore goes beyond prescribing unrelated entry functions in different limiting windows.

## 1. The physical chart and its remote convention

Take the slit chart of NEE51-7 with $a=i\tau$, $0<\tau<1$,
\[
  m(X)=\frac{X+a}{1+\bar aX},\qquad
  \psi(X)=\frac1{J(m(X))-J(a)},\qquad J(X)=X+1/X .
\]
Its slit $L$ is an analytic circular arc symmetric under $x\mapsto-\bar x$, and $\psi(-\bar X)=-\overline{\psi(X)}$. At each relative interior point of $L$ there are two angles with regular analytic charts entering from opposite sides. Write $x=\psi(X)$, $y=\psi(Y)$; on real observations use $x=\rho+iz$, $y=-\rho+iz$. Let $p=14/3$, $h=k/2$.

At finitely many distinct relative interior points of $L$ prescribe **arbitrary complex numbers at both angles of each point**, with zero allowed. Denote them by $A_\alpha$ at angles $\alpha=e^{i\theta_\alpha}$, choosing once and for all the real arguments $\theta_\alpha$. We construct the cosine $C_+$ of a true outgoing remainder with the following weighted remote asymptotics, for every fixed $0<|Y|<1$:
\[
             r^p Z_+(\alpha e^{-rz},Y)\longrightarrow
                       A_\alpha z^{-p},\qquad \Re z>0 .              \tag{1}
\]
Convergence is locally uniform. Different letters $z$ in this scaling and the physical height are distinguished by the arguments. The same assertion holds at any other regular angle outside the list with zero coefficient. On a fixed remote circle, the uniform upper bound at depth $r=-\log|X|$ is
\[
       r^p \sup_{X,Y}|Z_+(X,Y)|\le \max_\alpha |A_\alpha|+o(1).      \tag{2}
\]
For $C_-$ the profile moduli are reflected at $X\mapsto-\bar X$.

Here is a precise choice of signs. Our $C_+(x,y)$ changes sign on a generator of each punctured disk and is symmetric up to the determination. Write it as $\sqrt{XY}\,\widetilde C_+(X,Y)$ with symmetric single-valued factor on the product of punctured disks, which follows also directly from the integral below. Put
\[
 Q(X,Y)=\sqrt{\frac{(\psi(X)-\psi(Y))XY}{Y-X}} .
\]
This is symmetric and holomorphic without zeros on the bidisk, by univalence and the simple pole at zero, with removable diagonal. In the first remote convention use
\[
 Z_+(X,Y)=i\sqrt X\sqrt{1-Y/X}\,Q(X,Y)\widetilde C_+(X,Y)
                  \quad (|Y|<|X|).                                 \tag{3}
\]
Choose $\sqrt{\alpha e^{-rz}}=e^{i\theta_\alpha/2}e^{-rz/2}$, and the second square root at 1 near $Y/X=0$. Thus $Z_+^2=(x-y)C_+^2$. A change of determination of the cosine is allowed as usual. If two distinct radial angles have real arguments $\theta_\alpha,\theta_\beta$ and
\[
        0<\theta_\beta-\theta_\alpha+2\pi n<2\pi ,
\]
continuation of (3) to the second remote regime $|X|<|Y|$ on the radial product differs from the swapped convention by the factor
\[
                             \delta=(-i)(-1)^n.                      \tag{4}
\]
Indeed $\sqrt{1-Y/X}$ continues on this angular product by the principal square root. At $|X|\ll |Y|$ comparison with $\sqrt{1-X/Y}$ uses the argument $\theta_\beta-\theta_\alpha+2\pi n-\pi$ of $-Y/X$. The factor $Q\widetilde C_+$ is symmetric.

## 2. Actual exterior solution

For $\zeta$ on the slit use the complex axial source with
\[
 R_\zeta^2=-(x-\zeta)(y-\zeta)
             =\rho^2+(z+i\zeta)^2
\]
on real observations. Choose $R_\zeta\sim |(\rho,z)|$ far out. For a distribution $T$ of finite order on the arc define
\[
 C_+=\langle T,\cos(kR_\zeta)/R_\zeta\rangle,\qquad
 S_+=i\langle T,\sin(kR_\zeta)/R_\zeta\rangle .
\]
The total field is $e^{h(x+y)}+C_++S_+$. Outside a ball containing the complex-source singularities this is smooth axisymmetric, including at the axis by the $\rho^2$ dependence. Direct differentiation of the radial fundamental function gives the three-dimensional Helmholtz equation for every source there and hence for the pairing. For large real spatial radius $R$, uniformly in direction, $R_\zeta=R+i\zeta z/R+O(1/R)$ and $\partial_R R_\zeta=1+O(R^{-2})$, including any fixed finite number of source derivatives by the uniformly convergent square-root series. The outgoing remainder therefore has size $O(R^{-1})$ and its Sommerfeld derivative is $O(R^{-2})$. Reflect the conjugated distribution to $-\bar\zeta$ and use $-i$ in the sine term for the minus field. This gives the exact complex conjugate on real observations and the incoming remainder. No smooth belt of additional illumination has been used.

The sine quotient is entire in the complex arguments. The cosine quotient has the stated monodromy, since $X(\psi(X)-\zeta)$ is holomorphic nonzero on the disk, and likewise in $Y$. Choose its square root continuously along the arc. The mixed weighted equation is the actual one of NNT42, by physical differentiation and continuation. The sine terms at bounded $x$ satisfy $\log(2+|S_\pm|)\le C(1+\sqrt{|y|})$ by the power series or Cauchy estimates in the source. In particular none of these terms affects (1).

## 3. Both sides of a slit point

At a chosen $\zeta_0$, parameterize the arc by $\zeta(s)=\zeta_0+v s+O(s^2)$, $v\ne0$, and choose its orientation so that
\[
 \psi(\alpha e^{-rz})=\zeta_0+i v c r z+O(r^2),\qquad
 \psi(\beta e^{-rz})=\zeta_0-i v c' r z+O(r^2),
                  \qquad c,c'>0 .
\]
The estimates here and below are on compact subsets of the right half-plane. Take a smooth cutoff $\chi$ supported in a small interval about zero, equal to 1 near zero, and define two distributions
\[
      \langle T_\pm^{(0)},b\rangle
          =\int_0^\epsilon \chi(s)s^{-1/6}
                           \frac{d^5}{ds^5}b(\zeta(\pm s))\,ds .     \tag{5}
\]
Use independent coefficients for these two distributions. For $Y$ fixed remote the kernel in (3) near the source takes the form
\[
       (x-\zeta)^{-1/2} b(x,y,\zeta),\qquad
       b=\text{a determination of }\sqrt{\frac{x-y}{\zeta-y}}\,
                                    \cos(kR_\zeta).
\]
In particular $b$ at $x=\zeta=\zeta_0$ is a fixed sign independent of the side of the integration in (5). Different local choices of $(x-\zeta)^{-1/2}$ merely change the corresponding constant. The sign is independent of $Y$ by (3) and connectedness in the remote variable.

The leading term is given by differentiating the first factor five times and using the linear part of $\zeta(\pm s)$ in each derivative. Indeed on these nontangential compacta $|x-\zeta(\pm s)|\gtrsim r+s$ for the local piece. All terms involving fewer singular differentiations or an additional factor $s+r$ have normalized cost $o(1)$. For the leading term scale $s=ru$ and use dominated convergence with majorant $C u^{-1/6}(1+u)^{-11/2}$. The power is $r^{5/6-11/2}=r^{-p}$. The two entries at $\alpha$ are proportional, with a common nonzero factor independent of the sign in (5), to
\[
  (\pm 1)^5\int_0^\infty u^{-1/6}(z\pm i u/c)^{-11/2}\,du
       =(\pm 1)^5 c^{5/6}(\pm i)^{-5/6}
                          {\rm B}(5/6,p)\, z^{-p}.
\]
The beta evaluation follows first for a positive real coefficient of $u$ and real positive $z$, then by continuity from the right half-plane of the coefficient and holomorphic extension in $\Re z>0$. At $\beta$ the two $i$ signs reverse and $c'$ replaces $c$. The matrix after removing nonzero row constants has rows
\[
             (e^{-5\pi i/12},-e^{5\pi i/12}),\qquad
             (e^{5\pi i/12},-e^{-5\pi i/12}).
\]
Its determinant is $2i\sin(5\pi/6)\ne0$. Thus (5) realizes both prescribed amplitudes independently. Sum these constructions with disjoint supports for the different points.

The limits in (1) still hold if $y$ tends to infinity with $|y|=O(\log(1/r))$ on these same compacta. In that range the smooth factor and its first five source derivatives are at most $r^{-o(1)}$ by the cosine power series and fixed-radius Cauchy bounds. Its change from its value at $x=\zeta=\zeta_0$ costs $r^{-o(1)}(r+s)$ on the local piece, by the same derivative bounds in $x$. These errors still vanish. The leading sign remains fixed by (3).

## 4. Tangential bound

To justify (2), near one chosen point put $\eta=|x-\zeta_0|$. Split (5) by a smooth cutoff at $s=c_0\eta$ for $c_0$ sufficiently small. The first part costs $O(\eta^{-p})$ by direct differentiation. In the remainder integrate by parts five times so the differentiated weight is at most $Cs^{-31/6}$, including the transition. For each dyadic band of length comparable with $b$ the integral of $|x-\zeta(\pm s)|^{-1/2}$ is $O(b^{1/2})$ uniformly. This follows by projecting on a fixed local tangent with derivative bounded away from zero. Summing over the bands gives $O(\eta^{-p})$. Away from all chosen points the same integration by parts gives a uniform bound, since the distributions there have smooth densities. The endpoints of the slit are away from the supports. Near each of the two angles the physical distance $\eta$ is comparable with disk distance to that angle by the regular analytic chart. Consequently all tangential sequences have normalized limit zero, and all nontangential sequences are controlled by (1) with $\Re z=1$. This proves (2).

The slit has been chosen as a domain of holomorphy for the experiment, not proved to be a maximal first-inward domain of any pair of walls. The construction gives no incidence identity. It shows how much freedom remains under the actual Helmholtz equation and the two true radiation signs alone.