# The four independent mean signals of a narrow real angular pulse

This note computes the profile rank and the finite-dimensional calibration. The comparison is the analytic circle (AR3a),(AR4), with $U$ the wall coordinate, $A$ the transverse coordinate and $P(U)=V_A(0,U)$, $p_1=P'(0)=b^{5/2}$. The angular coordinates are those of (B1), with angle convention $z+iy=\rho e^{i\theta}$. The companion narrow-pulse estimates are required to transfer the signals to the actual nonlinear equations. The scope of the input used from those estimates is laid out in §4 below.

## 1. Variables

Let $r\ge128$ be a multiple of four, with the rows through degree $r$ already imposed. Add the block $r+1,\ldots,r+4$. Put $a_*=r/2$ and $0<\delta\ll1$. In the fast coordinate $t=U/\delta$, consider the real changes to the wall
$$
 \begin{split}
 h_1&=\delta^{a_*}\frac{U}{P(U)} h(t,\theta),
            \qquad h(t,\theta)=f(t)\cos\theta+g(t)\sin\theta,\\
 h_2&=\delta^{r-1}\frac{U}{P(U)} k(t,\theta).                    \tag{D1}
 \end{split}
$$
Here $f,g$ have compact supports in $(1,2),(3,4)$ respectively, with the same arbitrary finite list of homogeneous linear conditions permitted on each input separately. The lists can also differ. We include the zero moments $\int t f=\int t g=0$. A finite family of extra joint linear conditions may be imposed by requiring their restrictions on each input to vanish separately. These lists are fixed before choosing the profiles. The function $k$ has only angular modes $0,\pm2$, compact transverse support and Taylor series beginning at degree $r-1$ or later. The wall extension in the material change may include the specified normal cutoff equal to one on the wall.

The linear and quadratic Euler boundary changes in the reference coordinates are
$$
        -P h_1,\qquad
        -P h_2-h_1\partial_A e_1
                     -\tfrac12 h_1^2 V_{AA}\big|_{A=0},          \tag{D2}
$$
where $e_1$ is the first Euler field. The last term vanishes because $V$ has zero trace and (AR5) has no first normal derivative. This is the Taylor convention in which the second slot is the actual quadratic contribution, with the factor $1/2$ already included. Both components are those of $F+iW=e^{-i\theta}\sqrt\rho\,\mathcal U$. We shall use

* independent control of the four mean pressure coefficients $i_{j+2}$ of (C5) for $r\le j\le r+3$, by $g$ with $f$ fixed,
* cancellation of the pulse in $l_j(F)$ and the nonconstant part of $l_{j+2}(W)$ for $r\le j\le r+4$, by $k$.

The last degree needed for the second set is one larger. The resonance (C7) is what permits the shorter mean list.

## 2. The skew pairing and its rank under arbitrary finite restrictions

Let $|D|$ have symbol $|\xi|$ on the real line and use
$$
              \mathcal K p(t)=-\pi^{-1}
                       \int_{\mathbb R}\log|t-z|\,p(z)\,dz
$$
for $|D|^{-1}$ on compactly supported smooth zero-integral functions. This convention follows by integrating in the normal variable the Poisson kernel $a/(\pi(a^2+t^2))$ from zero to infinity against the input: the logarithmic constant cancels and the transform on these inputs is $|\xi|^{-1}$. On data supported away from zero, the kernel of $-|D|$ near the evaluation point is $1/(\pi(t-z)^2)$ by the normal derivative of the Poisson kernel.

For clarity the leading terms needed from the first normal derivative of $e_1$ in (D2), on the fast scale, are
$$
  \Re\partial_A e_1\sim\delta^{a_*}|D|(t h),
      \qquad
  \Im\partial_A e_1\sim-\delta^{a_*+2}\mathcal K(t\partial_\theta h).
                                                                    \tag{D3}
$$
These signs correspond to the negative datum in the first slot of (D2). In the frozen half-plane the first real field is the Poisson extension of $-t h$ after removal of $\delta^{a_*+1}$. With the same scaled normal variable $y=A/\delta$, its imaginary companion at the two-order shift solves the equation with source $-2\partial_\theta$ of the real field and zero bottom trace. Its Fourier particular solution is $-y e^{-y|\xi|}\widehat{t\partial_\theta h}/|\xi|$, giving (D3). This calculation is only of the limiting terms. The exact errors are needed as indicated in §4.

The mean imaginary bottom datum in the second slot of (D2), after division by $\delta^{r+2}$, consequently has the limiting value
$$
        B(t)=\frac{f(t)\mathcal K(zg(z))(t)-
                          g(t)\mathcal K(zf(z))(t)}{2p_1}.         \tag{D4}
$$
The real part of the datum has no contribution to the imaginary mean through the reference propagation, since angular averaging removes the only off-diagonal coupling. The pressure derivative of a positive datum uses $-|D|$. The four limits we require for the divided Taylor coefficients are
$$
     \delta^{j-r} i_{j+2}\ \longrightarrow\
     \mathcal L_j(f,g)=\frac{j+2}{2\pi p_1}
       \int t^{-j-3}\left(f(t)\mathcal K(zg(z))(t)-
                         g(t)\mathcal K(zf(z))(t)\right)\,dt,
       \quad r\le j\le r+3.                                      \tag{D5}
$$
Indeed the $(j+1)$-st derivative of the kernel at zero divided by $(j+1)!$ is $(j+2)/(\pi t^{j+3})$. In particular, the factor $p_1$ in (D4) is used only once.

**Rank lemma.** With any fixed finite lists of homogeneous linear restrictions as in §1, one can take one $f$ and four $g$ directions so that (D5) gives an invertible real matrix. The same assertion holds with any finite list of distinct nonnegative indices in (D5).

To prove it, first ignore restrictions on the $g$ directions and choose any finite number of nonzero $f_\nu$ satisfying all the $f$ conditions, with compact supports in pairwise disjoint open intervals whose closures lie in $(1,2)$. Each choice is possible by finite codimension. We show that all the functionals $\mathcal L_j(f_\nu,\cdot)$ are linearly independent on $C_c^\infty(3,4)$, interpreting the same integral formulas there even before imposing the zero moment. Drop the nonzero constants depending only on $j$. If their linear combination vanishes, there are real linear combinations $P_\nu(t)$ of the powers $t^{-j-3}$ with
$$
  \sum_\nu\int f_\nu(t)
                \{sP_\nu(t)-tP_\nu(s)\}\log(s-t)\,dt=0,
                     \qquad 3<s<4 .                              \tag{D6}
$$
Use the holomorphic continuation from this interval into the upper and lower half-planes with the corresponding branches of the logarithm. Both continuations vanish. The difference of their limits at $1<s<2$ gives, up to the nonzero common constant,
$$
 \sum_\nu \left\{s\int_{t>s}f_\nu(t)P_\nu(t)\,dt
                  -P_\nu(s)\int_{t>s} t f_\nu(t)\,dt\right\}=0.   \tag{D7}
$$
The limits hold by the locally integrable logarithmic singularity, for example by splitting at distance $\epsilon$ from $s$ and bounding the short integral by $C\epsilon(1+|\log\epsilon|)$ uniformly as the imaginary part tends to zero.

Consider the rightmost support interval first. Only its own term in (D7) remains there. Drop its index. Writing $A(s),B_0(s)$ for the two integrals, we have $s A=P B_0$. Differentiation gives $A=P' B_0$ since the endpoint contributions cancel. Thus $(sP'-P)B_0=0$. The function $B_0$ is not identically zero on that interval by its derivative $-s f(s)$, so $sP'-P$ vanishes on a nonempty open interval. The allowed negative powers force $P=0$. Descend through the finite list to prove independence.

The subspaces spanned for individual $\nu$ therefore form a direct sum. If there are $d$ restrictions on $g$, their common kernel has annihilator of dimension at most $d$, also algebraically without continuity assumptions on the functionals. Among more than $d$ of these subspaces at least one meets that annihilator only in zero. Take its $f_\nu$ as $f$. The restricted functionals on $g$ are independent, so evaluation onto the finite-dimensional output is surjective. Choose four real directions there dual to the four rows of (D5). This proves the lemma. In particular disjoint transverse supports do not eliminate the mean interaction. The nonlocal logarithmic operator is essential.

## 3. The finite real profile compensator

Consider the contribution of $k$ alone in the real second Euler boundary datum, namely $-\delta^r t k(t,\theta)$. For $j=r,\ldots,r+4$ the two real data we use are
$$
   d_j(k)=-[t^j]\,t k(t,\theta),\qquad
   e_j(k)=\frac{1}{(j-1)!}
                 \partial_t^{j-1}|D|(t k(t,\theta))\big|_{t=0}.  \tag{D8}
$$
These can be independently prescribed within the angular space $E=\operatorname{span}_{\mathbb R}\{1,\cos 2\theta,\sin2\theta\}$. Use cutoffs of the monomials $t^{j-1}$ near zero to prescribe $d_j$. Then use profiles supported away from zero, for instance in $(5,6)$, to correct the remaining $e_j$. The restrictions of those five functionals to this interval are integrals against nonzero constant multiples of $t^{-j}$, by the kernel calculation of §2. They are independent. This gives a fixed linear selection of compactly supported smooth profiles having the required initial vanishing. Their span is finite dimensional.

Use fast planar coordinates $y=A/\delta,\ t=U/\delta$. In degree $j$ let $T_{j+1}$ be the planar harmonic homogeneous polynomial for which $B_j=(T_{j+1})_y$ has value $d_j t^j$ and normal derivative $e_j t^{j-1}$ on $y=0$. These choices are unique because a homogeneous harmonic is determined by its two Cauchy coefficients and differentiation in $y$ is bijective between the harmonic spaces of positive adjacent degrees here. In fast coordinates, the scaled real degree $j$ and imaginary degree $j+2$ limiting terms from $k$ are
$$
                     B_j,\qquad -y\partial_\theta T_{j+1}.       \tag{D9}
$$
Indeed the real leading field has the Dirichlet and normal terms of (D8). The imaginary limiting field has zero trace, source $-2\partial_\theta B_j$ and normal coefficient of degree $j+1$ read by applying $-\mathcal K$ to $\partial_\theta(t k)$ at this order. The identity for the two normal derivatives follows by
$$
          (i\xi)^{j+1}(-1/|\xi|)=(i\xi)^{j-1}|\xi|.
$$
The differentiated multiplier is integrable at zero against the smooth profile transform for $j\ge1$, so this does not require a zero integral on $t k$. Direct differentiation of (D9), using $T_{tt}=-T_{yy}$, gives the same derivative relation. In the original variables and physical frame, the limiting contributions to $\delta^{j-r}l_j(F)$ and $\delta^{j-r}l_{j+2}(W)$ acquire the nonzero factors $b^{-j}$ and $b^{-j-2}$ respectively. Higher terms of the analytic coordinate change have smaller powers after this scaling due to their use of lower degree jets.

For each $j$ the map from $d_j,e_j$ to the real and nonconstant imaginary rows in this limit is onto $E\times E_*$, where $E_*=\operatorname{span}_{\mathbb R}\{\cos2\theta,\sin2\theta\}$. Here is the rank check. For a scalar $T$, vanishing of the first functional in (B5) implies that $T_y$ is symmetric in $y,t$. Then $\Delta(y T)=2T_y$ is symmetric, so if the second functional vanishes, $yT$ is symmetric too. In the two assertions one uses that the odd part is harmonic with zero derivative and zero value on the diagonal. Thus $T=tD$ and $D$ is symmetric, with both $tD,yD$ harmonic. The equations give $yD_t-tD_y=0$, so $D$ is radial. The radial equation $D''+3D'/R=0$ for a smooth radial factor of a linear harmonic forces $D$ constant. Its degree is $j>0$, so $T=0$. These two functionals are independent. In (D9) the second includes an angular derivative which is bijective on $E_*$ and kills the mean. Choose the input for its undifferentiated scalar functional to have mean zero. This gives a linear selection of $5$ real parameters for each $j$ and hence $25$ in all, with invertible limiting map onto the specified rows. In particular the second slot is used only for the projected angular equations here. No claim of a mean rank for the first variation is needed.

## 4. Required narrow-pulse estimates and exact row choices

The notation here specifies precisely how the algebra applies when the central comparison outside the tube is not rotational. Use the second central field $Z_2$ of (CS2) of **../mt-20261221/circle-return.md**, in the normalization in which the material correction of the second displacement must be removed. Near the seam the Euler field for this term is
$$
                    E_2= Z_2-s_2 V_A ,
$$
where $s_2$ is the extended second shift in (D1). The other terms of the material-to-Euler change contain the first shift, zero on a neighborhood of the seam for fixed $\delta$. The field $E_2$ satisfies the original homogeneous dephased equation on the local reference fluid and has real trace near the seam, by (D2). In particular $Z=\langle\Im E_2\rangle$ fulfills exactly (C2) with zero trace on that sheet. The contribution to the averaged rows uses this **exact** reference equation, not just the scaled limiting normal derivatives.

For application the following estimates on $E_2$ are sufficient. They are the inputs from the narrow-pulse proof. Each small-error assertion is on bounded coefficient sets including one derivative in those coefficients.
   
1. For $j=r,\ldots,r+3$ the scaled mean normals $\delta^{j-r}i_{j+2}$ converge to (D5), and $i_1,\ldots,i_{r+1}=o(1)$. The notation in the latter assertion means that each of the listed lower coefficients tends to zero. It is sufficient that the contribution of $k$ to the scaled limits in (D5) be zero.
2. For $j=r,\ldots,r+4$ take the real row $l_j(\Re E_2)$ projected onto $E$ and the imaginary row $l_{j+2}(\Im E_2)$ projected onto $E_*$. After multiplication by $\delta^{j-r}$, the linear contribution of $k$ converges to the invertible map in §3. The remaining contributions to these scaled rows from $f,g$ have bounded quadratic coefficients. For the limiting inverse argument below even convergence of these latter coefficients is unnecessary.
3. The contributions outside $E$ to both rows before scaling tend to zero through the required fixed smooth angular orders. The old projected rows for $j<r$ likewise tend to zero without scaling. Nonzero angular content outside $E$ from the global return must be controlled here, rather than dropped because the shapes in (D1) have few modes.

The errors in replacing the fully pulled-back nonlinear trial by this Euler contribution, and the strong field residual, are separate estimates in the physical return. We have stated the requirements on just the second central term to avoid applying a Fourier truncation to the true field.

## 5. Calibration before dividing back by the powers of the width

Let $\mathsf C$ be the real invertible four-by-four matrix (C10) of **edge-circle-resonance.md** at $j=r+2$, with all lower inputs held at zero. Given $c\in\mathbb R^4$ in any fixed bounded ball, put $d=\mathsf C^{-1}c$, in increasing order of the indices. We select the four $g$ coefficients and the $25$ coefficients of $k$ to enforce **at the finite positive width** the following equations for $E_2$:
$$
 \begin{split}
           i_{r+2+q}&=d_q,\qquad 0\le q\le3,\\
       \operatorname{proj}_{E} l_j(\Re E_2)&=0,\qquad
       \operatorname{proj}_{E_*} l_{j+2}(\Im E_2)=0,
                           \qquad r\le j\le r+4.                 \tag{D10}
 \end{split}
$$
Number the entries of $d$ from zero. The profiles are allowed to depend on the width and the parameter $c$; all remain in their fixed finite spans.

To solve, multiply the first four equations by $\delta^q$ and each projected equation by $\delta^{j-r}$. In coefficient variables $(v,w)$ for $g$ and $k$, the map of left sides has the form
$$
           (v,\ \mathsf B w+\mathsf P_\delta(v))+o_{C^1}(1)
$$
on fixed bounded sets. Here the dual directions of §2 are used; $\mathsf B$ is the fixed invertible matrix of §3; $\mathsf P_\delta$ is polynomial of degree at most two with uniformly bounded coefficients by §4. The scaled right side is $((\delta^q d_q)_{q=0}^3,0)$. The main map has explicit inverse $(v',w')\mapsto(v',\mathsf B^{-1}(w'-\mathsf P_\delta(v')))$. It and its first two derivatives are uniformly bounded on any fixed bounded ball. Applying that inverse gives the identity plus a $C^1$-small error. Contraction on a fixed enlargement of the right-side ball and ordinary differentiation give uniformly bounded selections, including first derivatives in $c$. The functions are smooth in $c$ for fixed $\delta$ by the finite inverse function theorem because the true central map is polynomial in the finite inputs at this order. The same construction works on a neighborhood of the chosen closed ball. It does not require a uniform inverse estimate for the unscaled moment equations.

Now remove the nonzero factors $\delta^q,\delta^{j-r}$. The projected equalities in (D10) are exact. This is essential: a small error in a scaled row need not be small in the original equation. The lower mean normal coefficients of the increment are $o(1)$. By (C10) and §3 of **edge-circle-resonance**, the mean rows at degrees $r+3,\ldots,r+6$ change by $c+o(1)$, the earlier mean rows by $o(1)$, and the unused coefficient $i_{r+6}$ has no effect on these conclusions. All statements hold with one derivative in $c$. The nonconstant imaginary rows before taking the zero-mean primitive, and the real rows, change by $o(1)$ by the exact cancellations and §4. Thus the finite pulse provides the four missing scalar directions while leaving the other measured rows small. This conclusion uses the second-order calculation and the lagged resonance. It would fail if the imaginary signal were replaced throughout by just the angular derivative of the first-order real data.
