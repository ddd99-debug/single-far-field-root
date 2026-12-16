# NFA53-2. The full directional finite part of the pure action pole

Keep NFA53-1 and NCM36-02,03. The circular mean asymptotic in NCM36-03 in fact holds **uniformly in the direction of approach**. For a genuine coefficient-one plane and a single legal axial obstacle,
\[
 D_D(1+t e^{i\theta})=\frac{\mathscr P}{t}+\mathscr B_D+o(1)
            \quad(t\downarrow0),\qquad
 \mathscr P=\frac{2k^2}{3}\int_{\mathbb S^2}(1-\mu)|f|^3\,d\omega>0,
                                                                         \tag{1}
\]
where $f=F/(4\pi)$ is the outgoing amplitude, $\mu=d\cdot\omega$ and
\[
 \mathscr B_D=\mathcal C_D+
      \int_{\mathbb S^2} e\log|f|\,d\omega+
      \int_{\mathbb S^2} k^2(1-\mu)\Re(\bar f f_1)\,d\omega
\]
with $\mathcal C_D,e,f_1$ precisely as in NCM36-03. The error is uniform over $\theta$; neither the angular zeros of $f$ nor the forward or backward pole is removed. By NFA53-1 this also gives the inverse action sum after its explicit path correction.

## 1. Reduction to a centered phase kernel

It suffices by NCM36-03 to prove convergence of the difference from the circular mean to zero. Use $x=1-\mu\in[0,2]$, $R$ the physical radius, and outside a fixed large ball write
\[
 s=w-1=e^{ikRx}Q(R,x)/R,\quad Q=f+f_1/R+O(R^{-2}),
\quad
 g=-\tfrac12 R^2 e^{-2ikRx}(\nabla s\cdot\nabla s)
           =g_0+g_1/R+O(R^{-2}),\quad g_0=k^2 x f^2 .
\]
The dot is bilinear. These estimates hold with fixed angular derivatives by the outgoing compact-source expansion and the regular zonal calculus. The spherical Jacobian reduces to $2\pi\,dx$ on angular factors. Write
\[
 H(q,y,\varphi)=\frac{\bar q-y e^{-i\varphi}}{q-y e^{i\varphi}},
 \qquad H^0=H-\fint H\,d\varphi .
\]
Values at isolated undefined arguments are immaterial. Centering the integrand with the spatial radial Jacobian gives precisely
\[
                 \Re\{g H^0(Q,tR,\theta-kRx)\}\,dR\,d\omega .
\]
This follows by separating the real and imaginary components of the gradient along the phase direction of $s-t e^{i\theta}$. On any fixed compact portion of the exterior the centered contribution tends to zero uniformly, by dominated convergence, since the nonzero real-analytic scattered field has a zero set of zero volume. At fixed $t>0$ the spherical limiting integral can be centered before the limit by NCM36-02.

## 2. The constant symbol along each radial test

First replace $g,Q$ by $g_0,f$ and start the model integral at zero. For $a=|f|>0$ let $y=tR/a$ in this paragraph. The centered phase is $\bar f/f$ times the nonconstant Fourier modes of
\[
                     \frac{1-y e^{-iu}}{1-y e^{iu}},
              \qquad u=\theta-kRx-\arg f .
\]
Their coefficients $b_n(y)$ of $e^{inu}$ are
\[
 \begin{array}{ll}
 n\ge1: & (1-y^2)y^n\ \ (y<1),\quad 0\ \ (y\ge1),\\
 n=-1: &-\min(y,1/y),\\
 n\le-2: &0\ \ (y\le1),\quad (1-y^{-2})y^{n+2}\ \ (y>1).
 \end{array}
\]
At $y=1$ the value of the quotient away from its removable angular point is $-e^{-iu}$. The coefficients follow from geometric series. Their absolute sum is bounded uniformly, and $\|b_n\|_\infty+\|b_n'\|_1\le C/|n|$ by the displayed expressions and their at most one interior extremum on each piece. Each $b_n$ vanishes at zero. At infinity all tend to zero except $b_{-2}\to1$.

Integrate in $R$ by parts on finite intervals from zero. For $x>0$ the factor $1/(nkx)$ is compensated by $g_0$, giving a summable bound $C a^2/n^2$ on both the upper endpoint and the derivative integral. Angular integration kills the upper endpoint as $R\to\infty$, using the ordinary Riemann–Lebesgue lemma for $n=-2$ and dominated convergence for the rest. The remaining integral for each fixed $x>0,a>0$ includes the factor
\[
                    \int_0^\infty b_n'(y)e^{-inkxa y/t}\,dy,
\]
which tends to zero by the same lemma. At $a=0$ the model term is zero. Dominated convergence and the summable majorant give uniformity in $\theta$. Subtracting any fixed initial interval makes no difference to the limit.

## 3. Replacing the symbols, including the cancellation set

Now put $y=tR$ and $\varphi=\theta-kRx$ again. We prove that both errors
\[
 (g-g_0) H^0(Q,y,\varphi),\qquad
      g_0(H^0(Q,y,\varphi)-H^0(f,y,\varphi))                         \tag{2}
\]
have vanishing spherical integrals in the limit, uniformly in $\theta$. All absolute estimates on uncentered differences apply also to their subtracted averages after at most doubling a bound uniform in the initial phase.

For $y>Y$ large compared with all amplitudes, $H^0(Q,y,\varphi)=e^{-2i\varphi}+O(1/y)$ and the difference of the two phases in (2) costs $O(1/(Ry))$. All absolute remainders have integral $O(1/Y)$. The first oscillatory term multiplied by $g-g_0$ has angular integral $O(R^{-2})$ by integration by parts in $x$ since the coefficient and its derivative are $O(R^{-1})$. This part tends to zero on $R>Y/t$.

On the part $y<\delta$ with $R\ge R_0$ the first term of (2) uses
\[
 |H^0(Q,y,\varphi)|\le C\min(1,y/|Q|)
\]
with the bounded interpretation at $Q=0$. Where $|Q|>\sqrt y$ this costs $O(\sqrt y/R)$. The remaining angular length is at most $C(y^\epsilon+R^{-\epsilon})$ for some $\epsilon>0$. Indeed $|f|\le\sqrt y+C/R$ there and the nonzero analytic $f$ has finitely many zeros of finite order on the closed interval. The resulting integrated bound is $O(\sqrt\delta+\delta^\epsilon+R_0^{-\epsilon})$.

For the second term of (2) put $a=|f|$. Where $y<a/2$ and $|Q-f|\le a/4$, the derivative of the **centered** phase with respect to its real two-dimensional first argument costs $C y/a^2$ on the joining segment. This follows by subtracting its value at $y=0$ before differentiation. Thus $|g_0(H^0(Q)-H^0(f))|\le C y/R$. If instead $|Q-f|>a/4$ here then $a\le C/R$, so $C/R^2$ suffices. For $y>2a$ the elementary bound
\[
 |H(Q,y,\varphi)-H(f,y,\varphi)|
       \le C\min(1,(R|f-y e^{i\varphi}|)^{-1})                    \tag{3}
\]
gives a weighted bound $C a^2/(Ry)\le C y/R$. These estimates yield $O(\delta+1/R_0)$ at small $y$, except when $a/2\le y\le 2a$.

Here is a uniform estimate of the near-cancellation region for **all** $0<y\le Y$. In the band $a/2\le y\le2a$, $|y-a|<b$, (3), the factor $|g_0|$ and $dR=dy/t$ give at most a constant times
\[
 x a\int_{|y-a|<b}\min\!\left(C_Y/t,\,
       \frac1{|y-a|+a\,\operatorname{dist}(\theta-\arg f-kxy/t,2\pi\mathbb Z)}
                           \right)dy .                              \tag{4}
\]
The sine bound for angular distance in the denominator uses $y$ comparable to $a$. The case $xa=0$ contributes zero. For $x,a>0$ put $h=2\pi t/(kx)$ and divide by distance from $a$ in bands of width $h$. The central band costs before the prefactor at most $C h a^{-1}\log(1+C_Y a/t)$ by integrating the cutoff reciprocal over a period. Band $m\ge1$ costs at most $C h a^{-1}\log(1+C a/(m h))$. Sum the latter by the decreasing-function integral up to $b$, and multiply by $xa$. This bounds (4) uniformly by
\[
       C t\log(1+C_Y/t)+C b(1+\log(1+C/b)).
\]
Thus the small-$y$ region previously omitted costs $o(1)$ as $\delta\downarrow0$ after the $t$ limit, by $b=2\delta$. The same estimate allows excising $|y-a|<b$ in the comparable band at any fixed positive lower $y$.

On the remaining compact bands $\delta\le y\le Y$ away from cancellation use $dR/R=dy/y$. The expressions (2) multiplied by $R$ have continuous limiting periodic functions of $\varphi$ with zero angular mean. Indeed $R(g-g_0)\to g_1$ and the centered phase difference multiplied by $R$ tends to the first derivative applied to $f_1$. Their convergence is uniform on the indicated sets. The first term need not be differentiated at cancellation; there its integral on the omitted band is bounded by $C b/\delta$ just by boundedness. For each fixed $x>0$, approximate the periodic functions uniformly by their Fejér sums and apply the Riemann–Lebesgue lemma in $y$ to every nonconstant Fourier coefficient, retaining the cutoffs. The estimates are uniform in the initial phase. Dominated convergence in $x$ suffices. Sending the cutoffs in the indicated order proves that (2) contributes zero. With the constant symbol calculation this proves (1).

No term of the finite part of a single body has been set to a common value at a match. Its difference for two matched bodies is exactly $D_\Omega(1)$ by continuity of the compact integral. In particular a direct subtraction of the poles is not a contradiction.