# A triangle test for unbounded separation of sublinear axial zero branches

## Statement

Let \(k>0\) and a real unit incident direction \(d\) be prescribed. Work in real orthonormal coordinates with third axis \(d\). Consider a bounded nonempty path-connected open material in three dimensions with a compact connected embedded one-sided smooth whole boundary and connected full exterior. Its total field for \(e^{ikx_3}\) vanishes on this boundary, with outgoing correction of leading term \(e^{ikr}F(\theta)/(4\pi r)\). There is no genus or joint-exterior condition.

Use either one of the two signs of the literal complex continuations, total or physical conjugate,
\[
 V=e^{\epsilon ikw}-S,\qquad S=\int\frac{e^{\epsilon ik r_y}}{r_y}\,d\mu(y),
                    \qquad \epsilon=\pm1,\qquad r_y^2=(Z-y)^2.
\]
Squares are bilinear. For the positive sign take the actual conormal into the fluid times surface measure divided by \(4\pi\), for the negative sign its conjugate, as given by Green's formula. The estimates work also for finite complex measures of compact support with the indicated marking.

Write \(q_y=y_1+i y_2\). Take a complex disk in \(b\) on which \(b-q_y\ne0\) with a continuous choice of \(\sqrt{b-q_y}\) on the compact source. Fix this marking. Set
\[
 Z_1-iZ_2=t^2,\qquad Z_3=w,\qquad Z_1+iZ_2=b-w^2/t^2,\qquad
 t=R x,\qquad X=(x,b).
\]
Here \(R\to+\infty\) on any sequence and the complex \(x\)-disk has closure disjoint from zero. Use relatively compact polydisks of these parameters. The distance is specified by
\[
 r_y=t\sqrt{b-q_y+
      (|y|^2-b\bar q_y-2w y_3)/t^2+w^2\bar q_y/t^4}
\]
with the chosen leading root.

There cannot exist three holomorphic functions \(M_i(X)=M_{i,R}(X)\), \(1\le i\le3\), on a fixed open parameter polydisk, giving zeros of this **one** signed total on this **one** marking, \(V(X,M_i(X))=0\), under the following uniform conditions. For constants \(0\le p\le q<1\) with
\[
                      p<1/4,\qquad 2p+q<1,                         \tag{1}
\]
assume \(|M_i|\le C R^q\) and the complex height triangle has side lengths between \(c R^p\) and \(C R^p\) and unsigned area at least \(c R^{2p}\), with fixed \(C,c>0\). Local uniform bounds on a smaller open polydisk suffice. In particular the separation can grow without bound.

Consequently, on any holomorphic finite-cover zero graph \(w=tG(t^{-1/h},b)\) with \(G(0,b)=0\) on an open offset patch, if the height has an unbounded leading power \(t^\rho\) with nonidentically zero coefficient, then \(\rho\ge1/4\). This is a restriction on the vanishing leading value of \(w/t\), in contrast to the case of a nonzero limiting value of \(w/t\). It does not assume the existence of such a graph, compare different markings, or decide general CB uniqueness.

## Proof

### Equation and a nontrivial lower bound

In the affine variables \(a=Z_1-iZ_2,\ c=Z_1+iZ_2,\ w=Z_3\) the Helmholtz operator is \(4\partial_a\partial_c+\partial_w^2+k^2\). With \(b=c+w^2/t^2\) this gives
\[
        V_{ww}+k^2 V+
             \frac{2}{R^2x^2}(x\partial_x+1+2w\partial_w)\partial_b V=0 .
                                                                    \tag{2}
\]
Indeed at fixed \(a,c\) the old \(\partial_w\) becomes \(\partial_w+2w\partial_b/t^2\), and the old \(\partial_a\) at fixed \(c,w\) becomes \(\partial_t/(2t)-w^2\partial_b/t^4\). This is also the starting equation of the bounded-separation calculation R2327. The argument below uses a closed complex height triangle.

Fix a closed ball of \(X\)'s with center \(X_0\) inside the polydisk and keep an extra margin. For sufficiently small fixed \(c_0>0\), on \(|w|\le c_0 R^2\) we have holomorphy in \(w,X\) and
\[
                        |S|\le e^{C_0 R}.                          \tag{3}
\]
This follows directly from the distance formula, since the radicand remains separated from zero and the distance has magnitude comparable to \(R\). In particular on \(|w|\le L R\) for any fixed \(L\), \(|V|\le e^{C_L R}\). The correction bound (3) has the **same** \(C_0\) for all these fixed \(L\), for sufficiently large \(R\).

Orient the triangle positively, using a single permutation on the connected ball for each \(R\). For a side from \(M_i\) to \(M_j\) write
\[
     M(X,y)=M_i(X)+yD(X),\qquad D=M_j-M_i,\qquad
     f(X,y)=V(X,M(X,y)),\quad 0\le y\le1 .
\]
Use all three oriented sides. The dummy variable \(y\) now denotes this side parameter only. On fixed margins in \(X,y\), the functions and any fixed finite number of their derivatives have bounds \(e^{C_*R}\) by the preceding estimates and Cauchy. The end values \(f(X,0),f(X,1)\) are zero.

At \(X_0\) at least one of these sides satisfies \(\sup |f(X_0,\cdot)|\ge e^{-C_1 R}\) with a fixed constant. In fact the height triangle contains a disk of radius \(c_1 R^p\) about its incenter \(w_0\) by area divided by semiperimeter. The maximum on this disk is at most the boundary maximum. Use \(n=\lceil A R/\log R\rceil\) with \(A>C_0+3\). By (3) on the circle of radius \(c_0R^2/2\) about \(w_0\),
\[
    |\partial_w^n S(X_0,w_0)|\le n! e^{C_0 R}(2/(c_0 R^2))^n
                    \le \exp((C_0-A+o(1))R).
\]
The same derivative of the plane has magnitude at least \(k^n e^{-O(R^q)}\ge e^{-o(R)}\). Thus the derivative of \(V\) has at least half this lower bound. The Cauchy estimate on the small inscribed disk gives the claimed boundary maximum since \((c_1R^p)^n/n!\ge e^{-C R}\). This step uses the exact incident plane.

### A weighted derivative estimate on the complex base

Take a real smooth cutoff \(\chi\) supported inside the fixed ball and equal to one in a smaller concentric ball. Put \(\Phi(X)=L |X-X_0|^2\), with a large fixed \(L\), and
\[
    \|f\|^2=\int_{\mathbb C^2}\int_0^1
       \chi^2 e^{-2R\Phi}|f|^2\,dy\,dX ,
\]
summing over the three sides when no side is specified. There is a constant \(C_2\) independent of \(L\) such that for every fixed \(L\) and sufficiently large \(R\)
\[
                           \|f\|\ge e^{-C_2 R}.                     \tag{4}
\]
Indeed the preceding boundary maximum at \(X_0\) persists up to a factor two on a neighborhood of \(X_0\) and a subinterval in \(y\) each of radius \(e^{-C_3R}\) by the uniform first derivative bound. The weight there is bounded below for every fixed \(L\) eventually. Choose \(L\) large enough that all errors on supports of cutoff derivatives involving any of the finitely many field and weight derivatives below have weighted norms \(O(e^{-(C_2+2)R})\). This is possible by the fixed positive distance there from \(X_0\), the uniform \(e^{C_*R}\) bounds and only polynomial factors in \(R\) for fixed \(L\). Write \(\mathcal E=e^{-(C_2+1)R}\) for an error allowance.

For holomorphic \(g\) equal to \(f\), \(f_y\), or first base derivatives of \(f\), and \(j\) a complex base coordinate, we have
\[
     \|(\partial_j-2R\Phi_j)g\|
         \le C\sqrt R\,\|g\|+O(\mathcal E),\qquad
     \|\partial_jg\|\le C R\|g\|+O(\mathcal E).                     \tag{5}
\]
Here \(\Phi_j=\partial_j\Phi\) is the Wirtinger derivative. To see this take \(v=\chi g\) with the weight \(e^{-2R\Phi}\) alone. The adjoint of \(\partial_j-2R\Phi_j\) is \(-\partial_{\bar j}\). Commuting the two in the squared norm gives the squared norm of \(\partial_{\bar j} v\) plus \(2R\int\Phi_{j\bar j}|v|^2 e^{-2R\Phi}\). Holomorphy leaves only a cutoff derivative in the former. Removing the derivative of \(\chi\) on the other side gives (5), including after integration over \(y\). In particular
\[
       \|\partial_x\partial_b f-4R^2\Phi_x\Phi_b f\|
                    \le C R^{3/2}\|f\|+O(\mathcal E)                \tag{6}
\]
by first using (5) for \(g=\partial_b f\) in \(x\), then for \(f\) in \(b\). Polynomial multiples of the original exponentially small cutoff errors fit into the stated allowance.

### A constant coefficient on each side, depending on the base

On a side put
\[
            A=(2M-x M_x)/D,\qquad B=M_b/D .
\]
Each of these and its first derivatives in base and side parameters is \(O(R^{q-p})\) on the smaller ball, by Cauchy, the lower bound for \(D\), and the upper bound \(O(R^p)\) for \(D\) on the larger polydisk. After multiplication of (2) by \(D^2\) it reads
\[
 f_{yy}+k^2 D^2 f+
     \frac{2D^2}{R^2 x^2}(x\partial_x+1+A\partial_y)
                    (\partial_b-B\partial_y) f=0 .                 \tag{7}
\]
The factor \(1-2D^2 AB/(R^2x^2)\) on \(f_{yy}\) differs from one by \(O(R^{2q-2})\). Define
\[
             L_D(X)=D^2\big(k^2+8\Phi_x\Phi_b/x\big),\qquad
                      H=f_{yy}+L_D f .
\]
Although \(L_D\) may be complex and differ across sides, it is independent of \(y\) along each side. Expanding (7) and applying (5)–(6) gives
\[
 \|H\|\le C R^{2p-1/2}\|f\|+
          C R^{p+q-1}\|f_y\|+C R^{2q-2}\|f_{yy}\|+O(\mathcal E).  \tag{8}
\]
Indeed the leading differentiated part \(x f_{xb}\) gives the stated \(8\Phi_x\Phi_b/x\) with the first error in (8). The mixed terms \(A f_{yb}-x B f_{xy}\) cost \(O(R^{p+q-1})\|f_y\|\). The lower terms \(f_b-(x B_x+B+A B_y) f_y\) satisfy the same bounds since \(2q-2\le p+q-1\). All constants are uniform on the three sides.

Since \(|L_D|\le C R^{2p}\), absorb the last derivative term in (8) to obtain
\[
   \|f_{yy}\|\le C R^{2p}\|f\|+ C R^{p+q-1}\|f_y\|+O(\mathcal E).
\]
Integration by parts at the two exact zeros gives \(\|f_y\|^2\le\|f\|\|f_{yy}\|\). With (4) and \(q<1\) these inequalities imply
\[
           \|f_y\|\le C R^p\|f\|,\qquad
           \|f_{yy}\|\le C R^{2p}\|f\| .
\]
Consequently
\[
      \|H\|\le C\big(R^{2p-1/2}+R^{2p+q-1}+R^{2p+2q-2}
                         +e^{-R}\big)\|f\|=o(\|f\|)                 \tag{9}
\]
by (1).

### The closed triangle forces a uniform lower bound

We show that (9) is impossible. Fix the base point temporarily. Put \(J=\Im(\bar f f_y)\) on one side. Then
\[
           J'=-\Im(L_D)|f|^2+\Im(\bar f H),\qquad J(0)=J(1)=0 .
\]
The constancy of the coefficient on this side yields
\[
       |\Im(L_D)|\int_0^1|f|^2\le\int_0^1|f H|,\qquad
       \left|\int_0^1 J\right|\le 2\int_0^1 |f H|.
\]
Holomorphy in the entire complex height triangle \(\mathcal D_X\) gives by Stokes
\[
     2\int_{\mathcal D_X}|V_w|^2\,d\mathrm{area}(w)
         =\Im\int_{\partial\mathcal D_X}\bar V\,dV
         =\sum_{\rm sides}\int_0^1 J\,dy .
\]
This formula does not need reality of any of the coefficients in (7). Integrating with the base weight shows that the weighted interior energy is \(o(\|f\|^2)\).

Let \(m_X\) be the area mean of \(V\) on this triangle. The triangle family, after translating and scaling by \(R^{-p}\), has bounded side lengths and area bounded below. Hence
\[
       \sum_{\rm sides}\int_0^1 |f-m_X|^2\,dy
               \le C\int_{\mathcal D_X}|V_w|^2\,d\mathrm{area}(w).
\]
Indeed affine maps of a fixed triangle to the rescaled triangles have uniformly bounded derivatives and inverse derivatives. Apply the ordinary trace inequality and the Poincaré inequality after subtracting the area mean on the fixed triangle. The Dirichlet integral is unchanged by uniform rescaling in two dimensions, and the full gradient integral of a holomorphic function is twice the displayed one. Thus \(\|f-m_X\|=o(\|f\|)\).

Finally for every complex number \(L_0\), every complex constant \(m\), and \(v\in H^2(0,1)\) with zero endpoints, there is an absolute bound
\[
          \|v\|_{L^2}\le C\big(\|v-m\|_{L^2}
                                        +\|v''+L_0 v\|_{L^2}\big).  \tag{10}
\]
Otherwise take a normalized sequence with the right side tending to zero. After extraction it tends in \(L^2\) to a nonzero constant. Testing the differential expression against any smooth interior test of integral one, with two derivatives transferred to the test, forces \(L_0\to0\) along this sequence. Hence \(v''\to0\), impossible by the zero endpoints and the Poincaré inequality. Apply (10) with \(m=m_X,\ L_0=L_D\) on each side, square, sum and integrate in the base. This contradicts (4), (9) and the bound for \(f-m_X\).

### Finite-cover consequence

If \(0<\rho<1/4\), write the leading height as \(a(b)t^\rho\). Restrict to an offset disk with \(a(b)\) bounded above and bounded away from zero and to a small \(x\)-disk with a logarithm. Turning the \(h\)-th root of \(1/t\) at the same \(t=Rx\) gives at least three distinct leading coefficients, since a positive rational \(\rho<1/4\) in lowest terms has denominator greater than four. Take three distinct rotations. Their leading heights are three distinct points of one circle, giving area bounded below after scaling by \(R^{-\rho}\) on the smaller disks. The remaining terms are uniformly \(o(R^\rho)\) by holomorphy. They are zeros on the identical marking since \(t,b\) are fixed and all the heights are \(o(R)\). The triangle result with \(p=q=\rho\) is a contradiction. This proves the stated consequence.
