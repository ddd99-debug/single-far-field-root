# NGF51-02. Two-entry transmission along an infinitesimal family imposes a scalar kernel identity

Use the rank-one alternative and the two variations of NGF51-01 §3 at an ordinary generic point. Write $u=s$, $a=f(s)$ on the $X$-flow. Define $V(b)=(k^2+b^{-2})/4$ and the scalar Riemann kernel $R(x,y;X,Y)$ for $R_{xy}=V(x-y)R$ with values one on $x=X$ and $y=Y$. At finite separated arguments the kernel from one leg to another is continued by the same determinations as the buffered independent evaluations in NSC22-01. We only use its Taylor expansion near a side $x=X$ with the path in the other variable fixed and avoiding the diagonal. With the two kernel choices in the following identity one has
\[
       \frac{R(f(s),s;f(t),A)}{R(s,f(s);t,c)}
                         =\frac{v(s)}{v(t)}                        \tag{1}
\]
near the diagonal on the local vertical flow. Here $v=Y(\chi^0)A$ from (6) of NGF51-01. In particular both mixed derivatives $\partial_s\partial_t$ and $\partial_s^2\partial_t$ of the logarithm of the left side vanish, with the branch near one. The scalar ratio in (1) is imposed by **two independent** columns $p,P^0$.

## 1. Kernel transmission

Take the horizontal infinitesimal variation at the base $t$ of the vertical flow, and propagate it along the linearized flow to the point $s$. At fixed independent physical arguments, the changes in $Q(a,u)$ come from the two leg inputs. The changes of $A,c$ are $v(t),1$ throughout this variation, by the constant $X$-coordinates. The change of $G$ is $\chi^0$. The forced changes of $a=f(s)$ are denoted by $\delta f(s)$; $u=s$ is held fixed. On the unperturbed vertical segment $W(a,A)=0$ for an open set of $a$ and $Z(u,c)=0$ for an open set of $u$. Thus their partials in the corresponding moving low arguments vanish there, using the *synthetic* free inputs along this segment. Their opposite columns are the constant $p,P^0$ of NGF51-01 (for the latter use the specified variation of $G$ in place of an intrinsic derivative). It follows that the first-leg change at fixed $a$ has boundary data $-p v(t)$ at the opposite test $A$, and the other has data $-P^0$ at $c$.

Here is more detail justifying the boundary data on the other characteristic and the use of the Riemann kernel. Normalize the free input in each incidence by its common coefficient on the two uses of the same leg. The normalized independent primitive there has differential $dM=K(\,\cdot\,;a) F_a\,da$, with the analogous equation at $u$. At the initial $a=f(t)$, when varying at **fixed** physical argument, its infinitesimal change is zero. Indeed the state change of the primitive is its integrand times the horizontal location change, canceled by translating the evaluation back to the fixed point. The unperturbed free input has its actual value at the initial state. The same argument applies to the $u$ leg. Thus the first-leg change at $a=f(t)$ is the same free input change at every opposite test, namely $-p v(t)$, and the second-leg change at $u=t$ is $-P^0$. These fixed-argument changes on the segment are the solutions of the linear Goursat equation with those constant characteristic data on its two sides. One can see this without granting any new physical solutions. At fixed base the changed free input on a leg contributes its normalized value plus the independent primitive of its change, with zero initial increment at the base. This is the one-leg part of the NSC22-01 Riemann formula and solves the mixed equation. Alternatively use the characteristic with constant data at $A$ and at $f(t)$ and its Volterra equation: the diagonal coefficient of the free input is one, so the leg input giving the first boundary datum is unique on a small $a$-disk. It is therefore exactly the kernel solution. The same holds in the other variable. The argument works on paths joining the marked test to the other low test by using the connected buffered independent determinations; after incidence normalization the increment of the same free-leg input is transmitted along these paths. Fixed incidence signs do not insert a further scale factor. In particular for the low order derivatives below all kernel integrals used are rational primitives, regardless of which diagonal-avoiding path is needed.

Because $W_a$ on this segment is zero, the moving partial of the joint equation is $Q_a=C$ (the unknown free derivative cancels from the difference). The first variation of $Q=0$ from NGF51-01 gives
\[
 C(s)\delta f(s)=
    p\,v(t) R(f(s),s;f(t),A)+P^0 R(s,f(s);t,c).                     \tag{2}
\]
At $s=t$ the right side is $p\,v(t)+P^0$. At any $s$ the horizontal column equation at the base $s$ itself shows that $C(s)$ is parallel to $p\,v(s)+P^0$. Since $p,P^0$ are constant and independent and both kernels are initially one, taking determinants in (2) proves (1).

## 2. Diagonal derivatives

Set $L=\log R(x,y;X,Y)$. Write
\[
    I=\int_Y^y V(x-t)\,dt,\qquad K=\int_Y^y V(x-t)^2\,dt .
\]
At $x=X$ the derivatives needed are
\[
  L_{xX}=I^2/2,\quad L_{yX}=-V(x-y),\quad
  L_{xxX}=I V(x-Y)-K-\tfrac23 I^3,\quad
  L_{xyX}=I V(x-y),\quad L_{yyX}=V'(x-y).                            \tag{3}
\]
Indeed for $\Delta=x-X$ put $I_0=I(X,y;Y)$ and
$Q_0=\int_Y^y V'(X-t) I(X,t;Y)dt$. Primes on $I_0$ mean differentiation of its first physical argument. The Volterra equation or successive mixed derivatives give
\[
 \begin{split}
 R={}&1+\Delta I_0+\Delta^2(I_0'/2+I_0^2/4)\\
     &+\Delta^3(I_0''/6+I_0 I_0'/6+Q_0/6+I_0^3/36)+O(\Delta^4),\\
 L={}&\Delta I_0+\Delta^2(I_0'/2-I_0^2/4)\\
     &+\Delta^3(I_0''/6-I_0 I_0'/3+Q_0/6+I_0^3/9)+O(\Delta^4).
 \end{split}
\]
Differentiating at fixed $x$ in the $X$ partial gives (3), using $Q_0=-V(X-y)I_0+K$ by parts and $I_0'=V(X-Y)-V(X-y)$. The integrands $V,V^2$ have rational primitives with no logarithmic residue. This verifies the announced low-order path independence.

At $a=f(s)$ put
\[
 I=\int_A^s V(a-t)dt,\quad J=\int_c^a V(s-t)dt,\quad
 K_A=\int_A^s V(a-t)^2dt,\quad K_c=\int_c^a V(s-t)^2dt,
\quad D_1=f',\quad D_2=f''.
\]
Here $D_1,D_2$ are scalars, distinct from the column $D$ in NGF51-01. For $V=V(a-s)$ and $V'=V'(a-s)$, the two mixed logarithmic derivatives of (1) give
\[
                          D_1^2 I^2=J^2,                            \tag{4}
\]
\[
 \begin{split}
 0={}&D_1^3(I V(a-A)-K_A-\tfrac23 I^3)
       -(J V(s-c)-K_c-\tfrac23J^3)\\
    &+ 2D_1 V(D_1 I-J)+(D_1+D_1^2)V'
             +D_2(D_1 I^2/2+V).                                    \tag{5}
 \end{split}
\]
For example the $ss t$ derivative of the first logarithm at $s=t$ is
$D_1(D_1^2 L_{xxX}+2D_1 L_{xyX}+L_{yyX}+D_2 L_{xX})$.
For the second it is
$L_{xxX}+2D_1 L_{xyX}+D_1^2L_{yyX}+D_2 L_{yX}$ with $x=s,y=a$, using evenness of the potential and oddness of its derivative. This yields the signs of the last two terms. No smallness of the physical pressure itself was used.
