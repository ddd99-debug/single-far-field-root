# NTI25-3. The positive critical weights at all tilts before removal of their two spherical tails

This is an unstacked form of N180 with the full angular tests. Work on the slab $t<e\cdot x<t+L$, with $|e|=1$, $L=\pi/k$, $\eta=\sin(k(e\cdot x-t))$. Assume transverse wall intersections with the faces, if any, and that the open slab meets $A$, hence $B$. Use transverse coordinates $y=x-(e\cdot x)e$. No change of the incident wave is made.

For either obstacle the positive critical solution of N180 is available, with the expansion
\[
 H_D=(\log|y|+c_D)\eta+O(1/|y|),\qquad
 \partial_{|y|}H_D=\eta/|y|+O(1/|y|^2).
\]
The $O(1/|y|)$ term admits the same order under one height or angular derivative. The full first transverse harmonic must be allowed: for an oblique cut it need not vanish. Here is a proof of the extension of N180. On a cylinder around $e$ beyond the housing use the Fourier basis $e^{im\theta}\sin(nk(e\cdot x-t))$. Normalize the decaying radial factors at radius $R_0$. For $n=1$, $m=0$ use the constant continuation plus the prescribed logarithm. For $n=1$, $m\ne0$ use $(R_0/r)^{|m|}$. For $n\ge2$ use the decaying modified Bessel factor of order $|m|$ with parameter $\gamma_n=k\sqrt{n^2-1}$, equivalently the minimizer of
\[
      \int_{R_0}^\infty r\bigl(|f'|^2+
                    (\gamma_n^2+m^2/r^2)|f|^2\bigr)dr,\qquad f(R_0)=1 .
\]
Its negative derivative at the rim is nonnegative and bounded by $C(1+n+|m|)$ by the form identity and the competitor $\exp(-(n+|m|)(r-R_0))$. The minimizer exists by coercivity and satisfies the ordinary radial equation. The comparison principle bounds it by both $e^{-\gamma_n(r-R_0)}$ and $(R_0/r)^{|m|}$ for nonzero order; at order zero use the exponential alone. Each comparison function has nonpositive radial equation residual, the minimizer lies between zero and one by truncation, and the decaying limit follows from its finite energy and the radial equation. Integrating $(r f')'=r(\gamma_n^2+m^2/r^2)f$ from infinity gives the derivative estimate with polynomial losses in $n,|m|$ and both decays to half power. The upper limit of $r f'$ is zero because it is monotone and a nonzero limit would violate decay. Thus the series converges with the indicated derivatives on remote cylinders. The boundary form is continuous on the trace space by the sine and circular Fourier norms as in N180. The bounded-cylinder coercivity and the negative-part proof there do not require rotations of the obstacle about the new $e$. They supply the same positive solution on the unbounded component and zero on bounded ones. The Green comparison gives
\[
     \pi L(c_A-c_B)=\int_{\partial B\cap I_t} H_A\partial_{\nu_B}H_B>0,
     \qquad H_A\ge H_B
\]
on zero extensions, since the additional radial terms tend to zero in the integrated Wronskian. In particular the two face weights
$h^\pm=(g_A^\pm-g_B^\pm)/(k(c_A-c_B))$
are nonnegative. In contrast to the axial case each is $1+O(1/|y|)$, without claiming exponential decay of that difference.

Write $Q_D=\partial_{\nu_D}H_D$ on the physical portion in the slab, with zero values on bounded-component sides. For the actual pair define $W=U_A^0-p$, including in the mixed countertest an extra smooth angular incidence in $U_A$ but **still subtracting only $p$**. Take any fixed transverse center $b\in e^\perp$ and put
\[
 I_R(b)=\int_{|y-b|<R}
       \{h^-(y)W(y+te)+h^+(y)W(y+(t+L)e)\}\,dy .
\]
At a match,
\[
 \begin{split}
 I_R(b)={}&\frac{\displaystyle\int_{\partial A\cap I_t}p Q_A
                        -\int_{\partial B\cap I_t}p Q_B}
                       {k(c_A-c_B)}
  -\frac{2i}{k}
        \left(e^{ikR}\mathcal A_+(b)-e^{-ikR}\mathcal A_-(b)\right)
       +O_b(1/R),\\
 \mathcal A_\pm(b)={}&
      \int_{\omega\cdot e=0,\ |\omega|=1}
                e^{\pm ik\omega\cdot b}a_\pm(\omega)\,d\ell_\omega .
                                                                    \tag{1}
 \end{split}
\]
All wall integrals include full physical surface area. The fields on the exposed faces of $B$ are those of the $A$ solution, since the exterior of $B$ is part of that same fluid. The formula with arbitrary tilt avoids any separate divergent integral of the transverse plane.

Indeed apply the bilinear flux of $H_D\nabla W-W\nabla H_D$ separately on the two fluid regions cut at the same remote cylinder. The wall term at each genuine matching wall is $-\int p Q_D$. The inward face derivatives yield the sum in (1) after subtraction and normalization. The difference of the two lateral terms uses $H_A-H_B=(c_A-c_B)\eta+O(1/R)$ and its radial derivative $O(R^{-2})$ also with the shifted center. At $y=b+R\omega$ the physical radius equals $R+\omega\cdot b+O_b(R^{-1})$ on this bounded height interval. The outward derivative of $W$ is
\[
  \frac{ik}{R}
    \{e^{ikR+ik\omega\cdot b}a_+(\omega)
                       -e^{-ikR-ik\omega\cdot b}a_-(\omega)\}
        +O_b(R^{-2}).
\]
Use $\int_t^{t+L}\eta\,dz=2/k$ in the slab coordinate to obtain (1) with the displayed sign. The local integrability on the cut faces follows as in N180 by extending the positive solution through its zero boundary. Regularity at transverse rims suffices; the orientation of $e$ creates no new rim charge.

In particular the demodulated mean of $I_R(b)e^{ikR}$ is $2i\mathcal A_-(b)/k$; the constant wall term cancels. Vanishing for $b$ in even a nonempty transverse open set implies that $a_-$ vanishes on the whole corresponding circle, by analyticity of the Fourier transform of a compact measure and its uniqueness. This includes odd angular data missed by a centered circle alone. Testing all tilts excludes the entire nonzero smooth incoming branch. There are admissible nonempty slab heights with transverse intersections for every tilt by openness and Sard. Thus this test does detect the mixed belt of R998.

The coefficients detecting purity arise solely on the distant cylinder. The remaining constant term is a retesting of the actual trace, as can be seen without any inference from analytic continuation. At a nonmatching pair use the $A$ field throughout the same formula. Then the $B$ term in its numerator is $\int_{\partial B\cap I_t} (U_A-p)Q_B$ in place of $-\int p Q_B$. The oscillatory part is unchanged. In particular even the full two-sided oscillatory tests on these positive weights, taken without the constant term, apply to a pure $A$ field against every strictly larger legal $B$. They do not by themselves establish any contradiction to a second wall.
