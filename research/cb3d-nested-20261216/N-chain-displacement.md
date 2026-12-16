# N205. The surviving displacement in N203 satisfies a fixed second-order equation

Keep N203. For the even number of intervening edges write
\[
             d=x_m-x_1,\qquad \Delta=C-A,\qquad
       \dot f=(A/A')f',\qquad Z=A/s.
\]
There are constants $\alpha_s,\beta_s=o(1)$ such that on every fixed compact disk
\[
 \begin{split}
 d&=\alpha_s Z+\beta_s/Z+O_D(s^{-1/4}),\\
 \Delta&=-2\beta_s/Z+O_D(s^{-1/4}).                                  \tag{1}
 \end{split}
\]
No lower bound on $|d|$ is needed. In particular the leading equation is not determined by the parity alone.

Take a smaller disk of one of the two growing rectangles. The three-circle calculation in N203 gives errors $O(s^{-3/2})$ there for both signs in (11), since the weight of the outer bound can be taken strictly below $1/8$. Choose the common logarithm near 1 here. By the end of N203, $\Delta=o(1)$ and both integers with this logarithm are zero. Derivatives of $\Delta$ up to any fixed order are $o(1)$ after reduction of the disk. The terms in (4) are invariant under change to the differentiation parameter $\tau=\log Z$ locally. Indeed $l$ and $B$ are invariant, and each of $l',q,D'$ changes by the same factor, with $l'l$ containing just one differentiated factor.

The odd half-difference of (11) divided by $h$ gives
\[
                      \Delta+d-\dot d=O(s^{-1+o(1)}).                \tag{2}
\]
In fact $B_h/h=-\dot x D/\dot D+O(1/s)$, and $C/\dot C=1+O(1/s)$ since $\dot A=A$, while the low-edge rational sum costs $O(s^{-1+o(1)})$. The term in $l'l$ is odd and costs $O(1/s)$. In the even part,
\[
 \tfrac12(J_h+J_{-h})
          =\frac{D}{\dot D}\left[
                \left(\frac{\dot x}{\dot D}\right)^{\displaystyle\cdot}
                              +q\frac{\dot x}{\dot D}\right]
          =\frac1A(\ddot x-\dot x/2)+O(s^{-2}),
\]
where $q$ in this formula uses the dot derivative. Indeed $\dot D,\ddot D,D$ all equal $A+O(1)$ here. The logarithm equals $(\Delta-d)/A+O(s^{-2})$. Addition of (11) for opposite signs, multiplied by $A$, therefore yields
\[
                 \Delta-d+2\ddot d-\dot d=O(s^{-1/2}),
       \qquad \ddot d-d=O(s^{-1/2}).                                \tag{3}
\]
Each left side in (2) and the second identity of (3) is holomorphic after passing to slowly growing disks, bounded respectively by $O_D(s)$ and $O_D(1)$ on fixed disks. By three circles again both identities hold to $O_D(s^{-1/4})$ on every compact disk, choosing the outer radius large enough first. As
\[
       (\,(d+\dot d)/Z\,)^{\displaystyle\cdot}
                        =(\ddot d-d)/Z,\qquad
       (\,Z(d-\dot d)\,)^{\displaystyle\cdot}=Z(d-\ddot d),
\]
ordinary integration from zero, using the bounds on $Z,Z^{-1},Z'/Z$ on compact disks, gives (1) by (2). The constants are $o(1)$ from their values at zero.

This does not force even a single one of these constants to be zero at finite $s$. For example the two independent leading behaviors are compatible with $d=o(1)$ on every fixed disk if the two constants decay slowly. A uniform macroscopic exclusion cannot result simply from replacing $o(1)$ by these explicit leading functions.