# A local test that can be inserted at any analytic exposed point

HM author theorem, with proof completed by mirror-dense-transfer.md and mirror-dense-law.md. This construction works in a neighborhood of a **single marked point** of an otherwise arbitrary smooth obstacle. It also admits globally real analytic perturbations when the original wall is real analytic. There is no distinguished physical axis, cylinder, planar band or crossing profile needed on the given wall.

## 1. Statement

Let $D$ be any legal smooth sound-soft obstacle in the problem, $P$ a point of a real analytic open patch of its wall, and $\mathcal B$ a fixed open real ball about $P$. Keep the preassigned $k>0$, unit $d$ and the actual unit incident $e^{ikd\cdot X}$. For all sufficiently small positive $T$ we construct legal obstacles $D_T$ tending to $D$ by ambient diffeomorphisms in $C^\infty$. Their actual total fields and pressures will be denoted by $U_T$ and $q_T=\partial_\nu U_T$. There is a connected real analytic wall neighborhood of $P$ in $\mathcal B$ for each $D_T$ with this property:

*No nonzero complex Helmholtz solution $Y$ on the fixed ball $\mathcal B$ can satisfy*
$$
                            \Im(\overline{Y}\,q_T)=0                 \tag{D1}
$$
*on an open neighborhood of $P$ on that wall.*

The comparison is local. It need not be outgoing or have controlled norm. The fixed ball in the statement is chosen **before** $T$, and the threshold for $T$ is independent of $Y$. The same exclusion holds on any nonempty open part of the connected analytic wall neighborhood, by analytic identity for fixed $T$.

One may choose either a perturbation supported in an arbitrarily small fixed real neighborhood of $P$, or a perturbation analytic near the entire wall, so in particular preserving global real analyticity if present. In the latter choice every prescribed finite order of the wall jets on a given mirror plane missing $P$ can be kept fixed. A reflection symmetry $J$ of the initial obstacle can also be kept, with the corresponding reflected support in the local choice. For these symmetry assertions the mirror plane is invariant under $J$.

These statements will imply density in the smooth topology, including within globally analytic walls in that topology, of the failure of the full real first shape correction. The result is for fixed comparison clearance. It is not an assertion that an analytic wall admits no local Cauchy solution with the same trace direction on a neighborhood of arbitrarily small width.

## 2. Real geometry and a scalar with a prescribed nonreal singularity

Use a real orthonormal frame $e_1,e_2,e_3$ with $e_1$ the outward normal at $P$. The longitudinal vector $e_3$ here is tangent to the wall and is unrelated to the given propagation direction. No replacement of the physical plane or its phase is made. For the basic construction use any such frame. If $P$ is fixed by the symmetry $J$, take $e_3$ normal to its fixed plane and $e_2$ in that plane. The outward normal $e_1$ is in the plane because the material is invariant. If $JP\ne P$, choose the radius below much smaller than $|JP-P|$.

Choose $R>0$ so small that the closed ball centered at $C=P-R e_1$ of radius $R$ is in the material except at $P$. This follows from the smooth one-sided tubular chart, or by using the bounded second derivatives of a local graph and making $R$ small. Introduce coordinates centered at $C$:
$$
 X=C+\rho\cos(\phi/R)e_1+\rho\sin(\phi/R)e_2+z e_3,\qquad
 n=\rho-R,\quad y=(X-C)\cdot e_2,\quad h=1+n/R.
$$
Use $(n,z,\phi)$ only near $P$, which corresponds to $(0,0,0)$. The **given** real analytic wall is $n=F(z,\phi)$ locally, own fluid $n>F$. It satisfies
$$
                 F(0,0)=0,\qquad F_z(0,0)=F_\phi(0,0)=0 .          \tag{D2}
$$
The reference circle of radius $R$ is tangent to the wall at one point. No part of it is required to be on the wall.

For $0<T<R/2$ put $a=R-T$ and define the real scalars
$$
 w_*=\frac{|X-C|^2-a^2}{2a},\qquad
 V_T=\frac{w_*^2+z^2}{2w_*(1+w_*/a)},\qquad
                         E_T=\exp(-V_T^{-1/3}).                     \tag{D3}
$$
The positive real branch is used. On the entire wall and on a real tubular neighborhood of width $T/8$ one has $w_*\ge cT$ by the interior ball, and $V_T\ge c' T$ there for small $T$. In particular these expressions are real analytic throughout that neighborhood. The formula for $w_*$ uses the polynomial squared distance, continued without conjugation.

Take a fixed real analytic factor $B(X)$ positive at $P$. We may take $B=1$ or the $2m$th power of the signed distance to the fixed mirror plane when $P$ lies off it. Put
$$
                    L_T(X)= B(X)y^2 z^2 E_T(X),\qquad
                    \varepsilon_T=\exp(-1/T^2).
$$
On the wall neighborhood the inverse deformation is described by
$$
               \Psi_T(X)=X-\varepsilon_T L_T(X)e_1,\qquad
                              D_T=\Psi_T^{-1}(D).                    \tag{D4}
$$
Outside a neighborhood of width $T/16$ of the original wall use a smooth cutoff of the displacement, making the map identity beyond width $T/8$. Such a cutoff equal to one on the smaller neighborhood is obtained from the smooth signed distance. In the local option insert a second fixed cutoff equal to one near $P$, supported in the prescribed neighborhood. Every fixed real derivative of the unscaled displacement with these cutoffs is bounded by a power of $1/T$. This follows directly from (D3), the two lower bounds and the cutoff construction. Hence the scaled displacement tends to zero with every fixed derivative and is $o(T)$ in value. The resulting map is an ambient diffeomorphism by the small derivative and compact support, and (D4) is its exact formula near the whole new wall in the analytic option. Thus legality, convergence and the asserted analytic regularity hold. At a mirror plane using the distance power, the map agrees with identity through order $2m-1$ there, so the intersection with the plane and all those surface jets are fixed.

For a symmetry $J$ fixing $P$, take $B$ invariant. Then (D4) commutes with $J$, using symmetric cutoffs. For $JP\ne P$ add the displacement $-\varepsilon_T L_T(JX)J e_1$ with the reflected cutoffs and use a factor $|X-JP|^4$ also in $B(X)$, so the sum fixes $P$ and its tangent plane. Use the mirror distance power in this $B$ if prescribed. This gives the same conclusions. Near $P$ the extra uncut expression $L_T(JX)$ is holomorphic and uniformly bounded on a fixed complex neighborhood, with all fixed derivatives bounded there after shrinking it. Indeed the reflected ball is separated from $P$ and the scalar factors in its (D3) stay uniformly away from zero there. In the locally supported option the reflected term can instead be absent near $P$.


## 3. Analytic control of the real wall chart

Use $\mathcal F_T(z,\phi,e)$ for the analytic normal graph obtained by replacing the first displacement $\varepsilon_T L_T(X)e_1$ in (D4) near $P$ by $B(X)y^2 e\,e_1$, keeping any reflected term there. Thus $n=\mathcal F_T(z,\phi,e)$ means that the resulting image point is on the original analytic patch. The implicit function theorem gives these functions on a fixed complex neighborhood of zero with uniform bounds, since the reflected term is absent or uniformly analytic and small there. They are real on real arguments. Set $F^0_T(z,\phi)=\mathcal F_T(z,\phi,0)$. Uniformly on a smaller neighborhood
$$
 \begin{aligned}
          &F_T^0=O((|z|+|\phi|)^2),\qquad
             |\nabla F_T^0|\le C(|z|+|\phi|),\\
          &\partial_e\mathcal F_T(z,\phi,0)
                   =\phi^2\,\big(B(P)+O(|z|+|\phi|)\big).
 \end{aligned}                                                       \tag{D5}
$$
For the second line differentiate the implicit equation. Its numerator has the exact factor $y^2=(R+n)^2\sin^2(\phi/R)$, and the transverse derivative in the denominator is nonzero. At the origin the displacement and graph normal are both $e_1$, and the possible reflected term has zero first jet. The actual graph $n=F_T(z,\phi)$ satisfies
$$
                    n=\mathcal F_T(z,\phi,\varepsilon_T z^2 E_T(X)). \tag{D6}
$$

Set $\ell=T^{2/3}$. On a fixed small real rectangle in $z,\phi$, the actual graph has a holomorphic extension in the two tangential variables to
$$
                    |\Im z|<cT,\qquad |\Im\phi|<c\ell               \tag{D7}
$$
with its first derivatives uniformly bounded there. In fact take the base graph $F_T^0$ on this strip and allow complex normal changes of size $cT$ from it. On its real rectangle $w_*\ge c_1 T$ by the interior ball and the $O(\varepsilon_T)$ change from the original graph. Pure imaginary increments of the two tangential variables on that graph change the **real part** of $w_*$ by at most $C(T^2+\ell^2)$ by uniform analytic bounds and reality. The additional normal change costs $C c T$. Thus for small fixed $c$ and small $T$ the three real parts of $w_*$ and $w_*\pm i z$ exceed $c_2 T$. The factors $1+w_*/a$ also stay in the right half-plane. This defines the branch in (D3) by the logarithms of the individual factors, and $|E_T|\le\exp(C T^{-2/3})$ on this set. Using half the normal disk for a Cauchy estimate, (D6) becomes a strict contraction in $n$ about the base graph with displacement smaller than any power of $T$. The analytic fixed point agrees on real points with the physical wall by (D4) and the cutoff locations. Cauchy estimates on smaller strips give the derivative assertions.

## 4. Complex path with fixed terminal parameter

Use
$$
             s=n-i z,\qquad q=-n-i z,\qquad
                    n=(s-q)/2,\quad z=i(s+q)/2 .
$$
This is the reason for the normalization in (D3). In these variables
$$
 \begin{split}
 w_*&=n+T+\frac{(T+s)(T-q)}{2a},\\
 w_*+i z&=(T-q)\big(1+(T+s)/(2a)\big),\\
 w_*-i z&=(T+s)\big(1+(T-q)/(2a)\big).
 \end{split}                                                         \tag{D8}
$$
For real $0\le q\le T$ and $|s-q|<c_3 T$ with small fixed $c_3$, $w_*$ is within $c_3 T/2+O(T^2)$ of $T$. Hence $V_T=(T-q)\Lambda_T(s,q)$, where $\Lambda_T$ is holomorphic and nonzero, uniformly close to $(T+q)/(2T)$ on this set up to $O(c_3+T)$, and
$$
                               \Lambda_T(s,T)=1                    \tag{D9}
$$
identically in $s$ near $T$. In particular the same branch as at zero is defined along the whole path before $q=T$. The exponential $\exp(-V_T^{-1/3})$ and every fixed $s,q$ derivative are bounded there by constants times powers of $1/T$ and $1/(T-q)$ times $\exp(-c_4 (T-q)^{-1/3})$ after a harmless shrink.

Define $s=m(q,\phi)$ by the continued equation (D6) in these coordinates, and $s=m_0(q,\phi)$ by the same equation without its last scalar parameter. For real $0\le q\le T$ and $|\phi|<c_5\ell$ these functions are holomorphic in $\phi$ and obey
$$
 \begin{split}
  & |m-q|+|m_0-q|\le C\ell^2,\qquad
                  |m_q-1|+|(m_0)_q-1|\le C\ell,\\
  & |m_\phi|+|(m_0)_\phi|\le C\ell .                                \tag{D10}
 \end{split}
$$
Both are locally jointly analytic through $0\le q<T$, and the model also through $T$. Indeed solve by contraction in $s$ in the disk $|s-q|<c_3 T$ with right side $q+2\mathcal F_T$. Use (D5), (D8)–(D9) and the tiny factor $\varepsilon_T$. The base right side differs from $q$ by $O(\ell^2)=o(T)$ and has $s$ derivative $O(\ell)$. The exponential term and its first derivatives are negligible. This gives (D10), with the actual endpoint by continuity. These analytic formulas agree with the real graph near the initial point by the uniqueness of the implicit branch. The model has a possibly varying complex endpoint $m_0(T,\phi)$, not assumed to equal $T$.


Put $x_*=T-q$, $\delta(x_*)=\exp(-x_*^{-1/3})$ and $z_*(\phi)=i(m_0(T,\phi)+T)/2$. For fixed $T$, uniformly in a smaller disk of angles, the endpoint difference is
$$
 \begin{split}
     m-m_0 &=\delta(x_*)\big(A(\phi)+O(x_*^{2/3})\big),\\
     A(\phi)&=\frac{2\varepsilon_T z_*^2
                      \partial_e\mathcal F_T(z_*,\phi,0)}
                         {1-i\,\partial_z F_T^0(z_*,\phi)} .          \tag{D11}
 \end{split}
$$
Indeed by (D9), $\Lambda_T=1+O_T(x_*)$ at the model evaluation, so the exponent correction is $O_T(x_*^{2/3})$. Taylor expansion in the scalar parameter at the model graph and division by one minus the mean $s$ derivative of the right-hand side between the two fixed points gives (D11). The denominator tends to the one displayed with error $O_T(x_*)$ since derivatives of the exponential term there are flat. Here and in this expansion the constants can depend on the selected $T$. Since $z_*=iT+O(\ell^2)$ and (D5) holds, $A$ has a double zero at $\phi=0$ and is nonzero on a punctured angular neighborhood. This zero is inside the actual tested patch, unrelated to any wall intersection.

The nonreal path has size $O(T+\ell)$ in Cartesian coordinates. For small $T$ it lies, together with small complex neighborhoods of its endpoints, inside the uniform holomorphic domain about $P$ of any Helmholtz solution on $\mathcal B$. Indeed the real Green formula on a smaller concentric ball has kernels holomorphic at complex evaluation points within a fixed fraction of its radius, using the complex square root positive on positive reals. The size of such a solution's analytic bound can vary. In contrast no uniform holomorphic neighborhood through the singular endpoint is assumed for the physical total $U_T$. Its actual derivative is continued in the next file.

