# A finite pressure slab inside a large sound-soft sphere

## SP1. Statement

Take the original unit wave number and coefficient-one incident plane $p(X)=e^{i d\cdot X}$, $d=e_z$. Let $U_R$ be the true total for the sound-soft sphere of radius $R$ centered at the origin. The letter $R$ in this chapter always denotes a **large physical radius**. The statement is local near a cap, and is used in CI for approximating satellite caps. No angular order is used as a separate incident wave.

Fix **any** $D\ge1$ and $P\ge1$. Let $\mathcal A$ be a nonempty open subset of the sphere of directions, with closure contained in
$$
                   -1/(2D)<d\cdot\omega<-1/(4D) .              \tag{SP1}
$$
For example take a small region with $\omega_x<-1/2$ and $\omega_y>1/3$, away from both the attachment and the axis of a negative satellite. For every sufficiently large $R$ there exists $\omega_R\in\mathcal A$ such that the actual total admits a Helmholtz continuation inward and
$$
  |U_R((R+s)\omega)|\ge c_D |s|
       \qquad(-D\le s\le0,\quad |\omega-\omega_R|\le P/R),       \tag{SP2}
$$
with $c_D>0$ independent of $R$. A translation of the sphere along the $x$ axis has exactly the translated field because the prescribed incoming plane is unchanged.

The point is that $D$ need not be small compared with the wavelength. The proof uses the exact outgoing radial factors, approximation of their action on the specified incident trace, and then a choice of patch on which the approximation is strong in physical coordinates.

## SP2. Exact normal transfer

Use the orthogonal decomposition by spherical harmonics on the **unit** sphere. Write $P_n$ for the projection at degree $n$, so the eigenvalue of $-\Delta_{S^2}$ is $L_n=n(n+1)$. For the scaled operator $A_R=-R^{-2}\Delta_{S^2}$ use the spectral numbers $a_n=L_n/R^2$. Put
$$
                  t(\omega)=d\cdot\omega,\qquad p_R=e^{iR t}.
$$
All $L^2$ norms on angular functions in this chapter use unit sphere measure.

On the $n$th degree the outgoing radial solution is proportional to $y_n(r)/r$ with
$$
 y_n''+(1-L_n/r^2)y_n=0,\qquad
 y_n=e^{ir}\sum_{m=0}^n c_m r^{-m},\quad
 c_0=1,\quad c_{m+1}=\frac{m(m+1)-L_n}{2i(m+1)}c_m .
$$
The recursion follows by substitution and terminates. The conjugate is the independent incoming solution, since $\Im(\bar y_n y_n')=1$ by the ODE and the limiting value at infinity. Thus there are no real positive zeros. For $S_n=|y_n|^2$ one has
$$
    S_n=\sum_{m=0}^n A_{nm}r^{-2m},\qquad
    A_{n0}=1,\qquad
    A_{nm}=\frac{2m-1}{2m}\big(L_n-(m-1)m\big)A_{n,m-1}.
$$
Indeed the odd powers cancel by the phases in the recursion, and the equation
$$
            S_n'''+4(1-L_n/r^2)S_n'+4L_n r^{-3}S_n=0
$$
gives the displayed coefficients. All are positive. The normal multiplier of an outgoing solution on the sphere, in the direction of increasing radius, is therefore
$$
 \begin{split}
 m_R(n)&=y_n'(R)/y_n(R)-1/R\\
       &=-\frac1R\left(1+\frac{\sum_m m A_{nm}R^{-2m}}
                                          {S_n(R)}\right)
                   +\frac{i}{S_n(R)}.                           \tag{SP3}
 \end{split}
$$
In particular $|m_R(n)|\le1+(n+1)/R$. For any fixed $0<\delta<1$, uniformly where $a_n\le1-\delta$,
$$
                  m_R(n)=i\sqrt{1-a_n}+o(1).                    \tag{SP4}
$$
For each fixed $m$, $A_{nm}R^{-2m}$ differs from $\binom{2m}{m}4^{-m}a_n^m$ by $o(1)$ uniformly in this range, setting an absent term to zero. This follows from the finite product, also when $n<m$ since $n$ is then bounded. The terms and their first moments in $m$ are dominated by the corresponding geometric bounds $(1-\delta)^m$ and $m(1-\delta)^m$. The series in the limit equals $(1-a_n)^{-1/2}$, proving (SP4).

Write $M_R$ for the angular multiplier $m_R(n)$. The true exterior Dirichlet trace of the scattered wave is $-p_R$. Projection of the actual equation in the exterior and the outgoing condition select precisely the factors in (SP3), so the physical conormal is
$$
                      q_R=i t p_R-M_Rp_R .                     \tag{SP5}
$$
For displacements $|s|\le D+4$ let $B_R(s,n)$ solve
$$
 B''+\frac{2}{R+s}B'+\left(1-\frac{L_n}{(R+s)^2}\right)B=0,
                      \quad B(0)=0,\quad B'(0)=1.
$$
For every fixed $K$, uniformly on $n\le K R$ and the indicated interval,
$$
 B_R(s,n)=B(s,a_n)+o(1),\qquad
          B(s,a)=\sum_{m=0}^\infty
                       \frac{(a-1)^m s^{2m+1}}{(2m+1)!}.        \tag{SP6}
$$
Indeed the first-order systems differ from those with $B''=(a_n-1)B$ by $O_{K,D}(1/R)$, so their integral equations and the exponential bound for a linear system give the assertion. For arbitrary $n$ the solution and its derivative have bound $C_D\exp(C_D n/R)$, using the pair $((1+n/R)B,B')$ whose matrix norm is $O(1+n/R)$.

There is an exact Helmholtz continuation, given on the annulus by
$$
               U_R((R+s)\omega)=
                       \sum_{n=0}^\infty B_R(s,n) P_n q_R .       \tag{SP7}
$$
Indeed for $n\ge K R$ with $K$ a sufficiently large constant,
$$
      \|P_n p_R\|_2+\|P_n(t p_R)\|_2
                        \le C\sum_{m\ge n-1} R^m/m! .
$$
Every polynomial of degree below $n$ on the sphere projects to zero there. The bound follows by the actual exponential series, and this tail beats any polynomial in $n$ times the stated growth of the radial functions, for large $R$. For fixed $R$ the decay as $n\to\infty$ is factorial up to exponential and polynomial factors. Differentiating radially by the ODE and using arbitrary spherical Sobolev powers proves smooth convergence on the annulus. Equality for $s\ge0$ follows by the two true Cauchy data. Analyticity of the Helmholtz solution gives the asserted continuation.

## SP3. Approximation for the actual incident trace

For $a(\omega)=1-t^2$ and any fixed polynomial $P$ we have
$$
       \|P(A_R)(h p_R)-P(a) h p_R\|_2\longrightarrow0,
                        \qquad h=1,\ t.                         \tag{SP8}
$$
Indeed conjugation of $A_R$ by $p_R$ gives multiplication by $|\nabla_{S^2}t|^2=a$ plus a first-order operator with coefficients $O(1/R)$ in every fixed smooth norm and $-R^{-2}\Delta_{S^2}$. The estimate follows by the finite product rule.

Fix $K>10$. For every continuous $P$ on $[0,(K+1)^2]$, (SP8) holds if the spectral multiplier is set to zero on degrees $n>K R$. Use uniform polynomial approximation and the tail bounds of SP2 for each polynomial. On compact families of continuous functions the convergence is uniform by a finite net. In particular the $L^2$ norm of the projection of $p_R$ onto $a_n\ge1-\delta$ is small in the limit as $\delta\downarrow0$. For this take a continuous cutoff equal to one for $a\ge1-\delta$, zero for $a\le1-2\delta$, with values between zero and one. Its limiting norm is bounded by the square root of the area where $|t|\le\sqrt{2\delta}$. The part above $K R$ is already negligible.

Apply this continuous multiplier assertion to $B(s,a)$ and $i\sqrt{(1-a)_+} B(s,a)$, with $s$ in the compact interval of SP2. Use (SP4) and (SP6) first on $a_n<1-\delta$ for the $M_Rp_R$ term and then the small norm just proved on the exceptional region, since the products are uniformly bounded through $K R$. For the other term of (SP5) use (SP6) directly. The high tail obeys the estimate of SP2. We obtain
$$
 \sup_{|s|\le D+4}
       \left\|U_R((R+s)\,\cdot)
                -i(t-|t|)B(s,1-t^2)\,p_R\right\|_2=o(1).         \tag{SP9}
$$
The main term on the illuminated set $t<0$ equals $2i\sin(ts)p_R$.

## SP4. A patch in physical units

Use as possible centers a smaller open region of positive area with closure inside $\mathcal A$. Integrate the squared error of (SP9) over the physical portions
$$
         |s|\le D+3,\qquad |\omega-\omega_0|\le(P+10)/R .
$$
Their average over the possible centers $\omega_0$ tends to zero. Indeed $(R+s)^2=O(R^2)$ in the volume element and each direction is used for centers in a set of measure $O_P(R^{-2})$, so (SP9) and Fubini apply. Choose a center $\omega_R$ achieving an error tending to zero.

Compare on this portion with the exact Helmholtz solution
$$
 V_R(X)=e^{id\cdot X}
      -e^{iR t_R}\exp(i(d-2 t_R\omega_R)\cdot(X-R\omega_R)),
                   \qquad t_R=d\cdot\omega_R .
$$
This is an estimate by a tangent-plane expression. Both wave vectors have unit length. At $X=(R+s)\omega$ the second exponent including the prefactor, after removing the factor $i$, is
$$
             Rt+st-2t_R\big((R+s)\omega_R\cdot\omega-R\big)
                              =Rt-st+O_{D,P}(R^{-1}),
$$
also with the first derivative of the error in $s$. This follows by $|\omega-\omega_R|=O_P(R^{-1})$. Thus $V_R=2i\sin(ts)p_R+O_{D,P}(R^{-1})$ with this derivative. The chosen portion has bounded volume, so the local $L^2$ norm of $U_R-V_R$ tends to zero. This difference solves the homogeneous Helmholtz equation on both sides of the sphere and across it. The harmonic lift times an extra exponential and the interior ball estimates give uniform convergence of its first derivatives to zero for $|s|\le D$, $|\omega-\omega_R|\le P/R$. Each point of this smaller portion has a unit ball inside the larger one for large $R$.

Since $U_R$ and the main term both vanish on the sphere,
$$
           |U_R((R+s)\omega)-2i\sin(ts)p_R(\omega)|
                                  \le o(1)|s|.
$$
By (SP1) and the strict margin on the centers, $|2\sin(ts)|\ge c |s|/D$, proving (SP2). The entire calculation of (SP8)–(SP9) used the specified unit plane. The tangent-plane expression was used only after the actual outgoing solution and its inward transfer were fixed.
