# NTC54-4. A trace obstruction for positive target tests against a real pure end

The following obstruction applies in particular to attempts to remove the signed inverse term in NTC54-1 by replacing its coefficient by a constant or a harmonic weight. It is a result about a class of dual tests. It says nothing against the full uniqueness statement.

In a target disk $t=|\alpha-1|<R$ with $R>1$ let $T$ be a locally integrable positive semidefinite symmetric matrix, and write
\[
       \nu=-\frac1{2\pi}\operatorname{div}\operatorname{div}
                                     (\operatorname{cof}T).
\]
Assume $\nu=p\delta_1+m\delta_0$ there, $m>0$, where $\delta_0$ is the atom at the actual wall value. The pole coefficient $p$ may have either sign. Suppose that the cost $\int_{t<r}\mathcal E:T\,dA$ is finite for some $0<r<1$ in a true pure experiment. Then $\operatorname{tr}T$ cannot be harmonic on the disk. More generally if its angular mean extends continuously to $t=0$ and tends to $c$ there, then $c=p$ under the additional local bound on $T$ near the pole, and for a.e. $1<r<R$
\[
           \int_{t<r}(\operatorname{tr}T-p)\,dA
                         \ge \pi m(r^2-1).                            \tag{1}
\]
In particular no majorant by a harmonic function of value $p$ at 1 is then possible. A nonnegative additional measure supported away from 1 in $\nu$ only strengthens the same lower bound.

## 1. The exact angular budget

Let $A(t)=\langle n^t T n\rangle$, $B(t)=\langle l^t T l\rangle$, so $A,B\ge0$. Apply the distributional equation to the circular test
\[
                         \varphi=(r^2-t^2)_+ .
\]
One may avoid a nonsmooth test by integrating first against an arbitrary smooth compactly supported function of $r$ on $(0,R)$. The resulting test on the plane is smooth and quadratic near 1. Inside $t<r$ the Hessian is $-2I$, and at $t=r$ its radial entry has the jump contribution $2r\delta_{t=r}$. Thus at a.e. radius
\[
       \int_{t<r}\operatorname{tr}T\,dA
           =\pi\big[p r^2+m(r^2-1)_+\big]+2\pi r^2 B(r).            \tag{2}
\]
For an extra nonnegative source the term $\pi\int (r^2-t^2)_+\,d\nu_{\rm extra}$ is added to the right. This proves (1).

## 2. The real outgoing cost fixes the pole coefficient

If $A+B$ tends to $c$ and $T$ is locally bounded near 1, (2) gives $B(t)\to(c-p)/2$ in essential limit there. For nonnegative matrices,
\[
       \mathcal E:T
       \ge \tfrac12 (l^t T l) E_l-(n^t T n)E_n .
\]
This follows by bounding each mixed entry by the geometric mean of that matrix's diagonals and completing a square. The integral of $E_n$ is finite in the true pure field. By NTC54-2, $E_l\ge c_0/t^3$ for some $c_0>0$ and all sufficiently small ordinary target values. Critical values have zero area. Therefore finite cost requires $\int_0^r B(t)t^{-2}dt<\infty$. This proves $c=p$ by the nonnegative limit. For harmonic trace the needed local bound follows by positivity, and the angular mean is the constant $c$. Equation (1) then contradicts the mean-value property.

In NTC54-1 the effective matrix after paying the radial energy is $T=A_n nn^t+A_l ll^t$. In a disk of radius less than the exterior test radius $s$, it has $\nu=\delta_0$. Indeed the Green calculation tested against any compact smooth scalar potential in place of $Q$ gives the wall evaluation; the point evaluation at 1 arising from the Green kernel is canceled by adding $p_0 nn^t$, whose displayed operator is $\delta_1$. Equivalently, for a smooth compact function $f$, polar integration gives $\int nn^t:\operatorname{cof}D^2 f\,dA=-2\pi f(1)$, and the same integration by parts as in NTC54-1 transfers the $m_0$ term to the radial component. Thus (1) applies with $p=0,m=1$. The positive trace excess beyond $t=1$ is forced by the location of the wall, independently of any choices of $a,c,m_0$ in that construction.

A harmonic trace is relevant because for the compact shell, $4\pi^2\operatorname{tr}(\mathcal E_\Omega-Z_\Omega I)=\Delta D_\Omega$ with compact potential. Testing it against a function harmonic on a neighborhood of the support identifies its signed moment with half the weighted total energy. The obstruction shows why this direct replacement cannot coexist with a finite-cost positive wall test on the whole disk. It does not forbid using a more specific relation among the actual inverse positions or a test with negative sources or sign-changing matrix.