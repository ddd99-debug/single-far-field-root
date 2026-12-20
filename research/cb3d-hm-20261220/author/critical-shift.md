# Comparing singular moments at shifted orders

HM author theorem. This strengthens critical.md to a leading-amplitude hypothesis, including the possibility that the coefficient of its Sturm equation has the wrong sign or vanishes. It treats the exceptional centrifugal level $k^2 a^2+1/4\in\{1,4,9,\ldots\}$.

Use critical.md through (C1) and **replace** (C2) by
$$
            B(s,\phi)=D(\phi)+O(|s|),
 \qquad 0\le\arg s\le\omega,                                     \tag{C8}
$$
uniformly, with the same radial holomorphy, $D$ real analytic and real valued, not identically zero. No sign, second coefficient, or control of the variable $L$ in (C2) is required. One may multiply $s^{-1}$ in (C1) by $s^{4j}$ with any fixed integer $j$. The following statements hold.

1. Any two nonzero real solutions as in that theorem have the **same** leading degree $m$.
2. If there are two independent such solutions, $D$ is constant and their angular coefficients $A_1,A_2$ have a nonzero constant Wronskian. In particular every real subspace consisting of $J$-even solutions has dimension at most one. The same holds for any common reflection parity.
3. Thus an actual $J$-symmetric experiment with any such collar always fails $Ta=\beta$. Without $J$ the failure holds for any nonconstant $D$. No local phase assumption on the solutions or control of the unknown pressure is needed.

For the first-equation implication, if the geometry is $J$ symmetric, the actual pressure is $J$ even. The glued field is likewise even in this collar since it agrees in $E$ by covariance and satisfies the continued equation. The independence of its two phases is exactly as in critical.md.

## 1. The third Taylor coefficient

Use the analytic continuation $F$ of critical.md §3. With
$$
 P=\mathcal P,\qquad T=2k^2 c-2c^{-3}(\partial_\phi^2+1/4)
$$
write
$$
 F_i(s)=s^{m_i-1}
       (A_i+s^2 B_i+s^3 C_i+O(s^4)),\qquad
 B_i=-\frac{P A_i}{4(m_i+1)},\qquad C_i=\frac{T A_i}{4(m_i+1)} .
 \tag{C9}
$$
Here $B_i$ denotes a pressure coefficient, not the amplitude in (C8). To verify the last coefficient, use transverse angle $\theta=\arg(s+i\xi)$ and radius $\rho$. The degree $m$ term is $\rho^m A\sin(m\theta)/m$, where $m=m_i$. The linear variation of the potential is $(\xi-s)T$. Thus the degree $m+3$ term is $\rho^{m+3}(T A) f(\theta)/m$ with
$$
 f''+(m+3)^2 f=(\cos\theta-\sin\theta)\sin(m\theta),\qquad
 f(0)=f'(\omega)=0 .
$$
Put $b_1=1/(8(m+2)), b_2=1/(16(m+1))$. The solution is
$$
 b_1(\sin((m+1)\theta)+\cos((m+1)\theta))
 +b_2(\sin((m-1)\theta)-\cos((m-1)\theta))
 +(b_1-b_2)(\sin((m+3)\theta)-\cos((m+3)\theta)).
$$
It has $f'(0)=m/(4(m+1))$. This gives (C9) since the Taylor coefficients of $F$ are the normal ones at the model ray.

## 2. A common singular weight for two actual solutions

Use the tests of (C6) at
$$
      \lambda_i=\Lambda+m_i-2,\qquad \Lambda=4n+2/3 .
$$
They are allowed orders because $m_i=2\bmod4$. After rotation, including the factor in (C8), both rows have the same $t^{4j-\Lambda}e^{-t^{-p}}\,dt/t$ and common phase $e^{i\omega(4j-\Lambda)}=\pm i$.

The normalized factor of (C6) through index two on angular order $b$ is
$$
           1+\frac{P_b}{4(\lambda_i-1)}s^2+O_b(s^3/\lambda_i),
 \qquad s=e^{i\omega}t,                                          \tag{C10}
$$
where $P_b$ is the eigenvalue of $P$. Indeed in (M5) the constant-in-angle potential coefficient $P_b$ gives exactly $P_b\cos(\lambda_i\theta)/(4(\lambda_i-1))$ at index two. Index three is also nonresonant, and higher indices including logs are $O_b(|s|^{4-\varepsilon}/\lambda_i)$.

We will test row one with $\Phi A_2$ and row two with $\Phi A_1$, for arbitrary fixed real trigonometric polynomial $\Phi$. We detail why this comparison is valid **before** the large-order limit. The $A_i$ have real analytic angular extensions by critical.md §2. Cut the test profiles at order $B_*=\lceil C_*\log(2+\Lambda)\rceil$, incurring an angular error in any fixed derivative at most $O(\Lambda^{-M})$, with $M$ as large as needed by choosing $C_*$. Apply the finite Green identities at $s_0=(1+B_*)^{-K}$ for sufficiently large fixed $K$ and large $n$.

Here are uniform bounds through this cutoff. In (M5) on frequencies $b\le B_*$ the potential coefficients cost $C^{a+1}(1+B_*)^2$ at degree $a$. Thus the angular log-polynomial bound at index $q\ge1$ there holds with base $C(1+B_*)^2$ by the same convolution majorant. Its evaluation on the rotated arc has the same fixed loss $|s|^{-\varepsilon}$ as on the real axis. Consequently the remainder in (C10) on the ray and arc is $O((1+B_*)^{C}|s|^3/\lambda_i)$ with index three counted without log loss. The Green bounds before integration and rotation, including the outer arc, are at most $(C(1+B_*)^{C K})^{C\Lambda}$.
For example the uncancelled volume terms in (M4) have base at most a fixed power of $C(1+B_*)$ by summing the same geometric tails, and integration of $\rho^{-5/3-\varepsilon}$ against $\rho\,d\rho$ is harmless. The model trace error (C5) has rate strictly greater than one, unchanged after absorbing any fixed powers of $s$, and (C10) is bounded. The small inner arc is taken to zero at fixed order as in (C6).

Normalize all integrals by
$$
 I_0,\qquad I_a=\Gamma((\Lambda-4j-a)/p)/p,\qquad
 I_a/I_0\sim(\Lambda/p)^{-a/p}
$$
for each fixed $a\ge0$. The above Green and outer bounds divided by $I_0$ are smaller than every power of $1/\Lambda$, as are the gamma tails beyond the shrinking $s_0$ and the error of rate greater than one. After (C10) the angular truncation in the two displayed terms may be removed with integrated normalized error $O(\Lambda^{-M})$, using boundedness of the rotated amplitudes. The integrated remaining error is $O((1+B_*)^C I_3/(\Lambda I_0))=o(I_3/I_0)$. This proves the claimed comparison.

## 3. Successive coefficients

For each $i$ consider the row with angular test $\Psi_i=\Phi A_{3-i}$. Up to $o(I_3)$ before normalization, it says that the imaginary part of the integral in the common weight, integrated in angle as well, of the following expression is zero:
$$
       B(s,\phi)\,(A_i+s^2B_i+s^3 C_i)
                \left(\Psi_i+\frac{s^2}{4(\lambda_i-1)}P\Psi_i\right).
 \tag{C11}
$$
Subtract the two rows. Their entire leading term cancels pointwise. Since $e^{2i\omega}=-i$, division by $I_2$ and the limit give
$$
             A_2 B_1-A_1 B_2=0.                                 \tag{C12}
$$
Here and below all $\Phi$ are tested, and $D$ is nonzero on a dense set. Hence this term cancels *with its full unknown amplitude*. Put $E_i=A_{3-i} P(D A_i)$. The terms from $P\Psi_i$ with the leading amplitude $D$ give in the difference
$$
          -\frac{I_2}4\int\Phi
           \left(\frac{E_1}{\Lambda+m_1-3}-
                 \frac{E_2}{\Lambda+m_2-3}\right)\,d\phi .
 \tag{C13}
$$
Here we used self-adjointness of $P$ on the circle. Replacing $B$ by $D$ in these terms costs $O(I_3/\Lambda)$ by (C8). The remaining contribution is
$$
          I_3\sin(3\omega)\int\Phi D(A_2 C_1-A_1 C_2)\,d\phi+o(I_3).
$$
Because $I_3=o(I_2/\Lambda^2)$, the orders $I_2/\Lambda$ and $I_2/\Lambda^2$ successively give
$$
                 E_1=E_2,\qquad (m_1-m_2) E_1=0.
$$
Consequently the rational difference in (C13) vanishes exactly. Since $\sin(3\omega)\ne0$, we obtain $A_2 C_1=A_1 C_2$. Use the identity
$$
                     T=4k^2c-P/c.
$$
Together with (C9) and (C12) this gives
$$
        k^2c\, A_1 A_2\left(\frac1{m_1+1}-\frac1{m_2+1}\right)=0 .
$$
The two angular functions are nontrivial analytic functions. Thus $m_1=m_2$ even in the exceptional case.

For equal degrees (C12) implies that $W=A_1 A_2'-A_2 A_1'$ is constant, and $E_1=E_2$ gives $2D' W=0$. If $W=0$, the leading angular functions are proportional by ordinary analytic uniqueness. A nonzero combination cancelling that leading coefficient would have strictly higher degree, which was just ruled out. Thus independent solutions require $W\ne0$, so $D$ is constant. In particular if both functions are even in the angle, the Wronskian vanishes at zero. The same is true when both are odd. This proves all the assertions.

The requirement of a common parity has content for constant $D$. The local construction of critical.md with potential on angular order $b>0$, with a **scalar** flat perturbation in its meridian equation, gives one scalar meridian solution. Multiplying it by $\cos b\phi$ and $\sin b\phi$ gives independent real germs on the same two rotational walls and constant nonzero Wronskian of their leading coefficients. One uses the order-$b$ potential in the separated factors as well. Both have the critical profile. This is the local mechanism of P102 in the presence of the additional mirror symmetry. A prescribed single plane is not obtained from these two angular factors.
