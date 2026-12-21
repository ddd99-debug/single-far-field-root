# The finite periodic gap forces a quantitative physical reflection discrepancy

## 1. Statement

Use the whole circular geometry, (PC1)–(PC8) of **ring-pencil** and (PA1)–(PA11) of **sp16-pc-anchors**. In particular we have a legal smooth material with the stated orthogonal circular seam, fluid \(a>H(u,\theta)\), and a positive diagonal in the unbounded common exterior. No symmetry of either open face is required. Write
\[
   \mathcal W=U_A-U_A\circ M,\qquad
   \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)},\qquad p=e^{iz_{\rm phys}}.
\]
Take \(K\) as in (PA10). Fix the local graph bounds on the entire seam through order \(K+20\) with chart margins. This deliberately generous finite choice gives all field bounds used here by §2 of **sp16-pc-anchors**. The earlier choices determining \(K\) use only low-order bounds. In addition to the own geometry used there, fix a positive clearance path in the unbounded common exterior from \(Y_0=(b+t_*)e_z\) to \(R e_z\) at a radius \(R\ge 10 R_b\). It suffices to specify its number of steps \(J_c\) at most \(h_c/2\) apart with all balls of radius \(4h_c\) in that exterior, \(0<h_c<\min(t_*/128,1/4)\). For a fixed exposed body such a finite chain exists by openness and connectedness. Uniformity over bodies uses a common clearance and number of steps. Choose \(t_*\) small enough for the local construction and, when using the sign tests, as in §5 below.

Let \(\mathcal L_j\) denote the left side of (PC2), for the **finite** list \(\mathscr J=\{2,6,10,\ldots\}\cap[2,K]\). Suppose for \(0<\sigma\le1\)
\[
             \sigma\|p_j\|_2\le C_{\rm gap}\|\mathcal L_j p_j\|_2
                    \quad (j\in\mathscr J) .                     \tag{PG1}
\]
These inequalities are required on smooth real periodic functions, with **one real linear condition permitted in total**. Thus at most one \(j\) may require restriction to the kernel of one real linear functional. Use normalized angular measure throughout. Here \(C_{\rm gap}\ge1\) is fixed independently of \(\sigma\).

If \(|E|\) is bounded away from zero, take
\[
   \sigma=\min(1,\ \text{second smallest absolute eigenvalue of }
        \bigoplus_{j\in\mathscr J}[-\partial_\theta^2-V+\lambda_j W])
                                                                    \tag{PG2}
\]
with periodic conditions, counting multiplicity. The direct sum has discrete spectrum by the periodic Laplacian and bounded real potentials. For positive \(\sigma\), discard the scalar projection onto one smallest absolute eigenvector, chosen within a single block. Indeed for \(p_j=f_j z,\ f_j=|E|^{(j+1)/2}\), (PC2) is \(2E f_j(-z''-Vz+\lambda_j Wz)\). Orthogonal spectral expansion proves (PG1) with
\[
          C_{\rm gap}=\max\left(1,\max_{j\in\mathscr J}
                        \frac{\max f_j}{2\min(|E| f_j)}\right).
\]
The discarded functional acts on \(f_j^{-1}p_j\). When \(W\ge0\), lower bounds on the second periodic level at \(j=2\) and on the first level at \(j=6\), both positive, give a lower bound in (PG2) by the minimum principle. The latter bound is unnecessary if \(K<6\). In degenerate cases one may instead prove (PG1) directly without dividing by \(E\).

There are finite \(C,P>0\) depending only on the stated geometric data and \(C_{\rm gap}\), independent of \(\sigma\), such that
\[
  \boxed{\displaystyle
        \|\Pi_{\le \lceil C\sigma^{-P}\rceil}(F_A-F_A\circ M)\|_2
                          \ge \exp[-C\sigma^{-P}].}               \tag{PG3}
\]
In particular small complete far-field discrepancy forces the second periodic gap in (PG2) to be small, at least in the quantitative sense \(\sigma\le(C/\log(1/\mathcal E))^{1/P}\) when \(0<\mathcal E<1\). Equality forces two exact null directions already **within the finite list**. Even if \(E\) degenerates, the latter exact assertion follows by the phase filtration of **ring-pencil** §4, since (PA11) bounds the leading order of every real phase by \(K\). A finite real sign test, with no chosen nonzero reading, follows in §5. The constants need not be numerically small. The proof gives a direct way of retaining the individual bounds before coarsening to (PG3).

## 2. Stable triangular use of the fifth-order equation

In the transverse coordinates \(w=s_1+i s_2\) of (PC1) let \(P_l^c\) be the degree-\(l\) transverse Taylor polynomial of the pulled back \(\sqrt\rho U_A\), with ordinary monomial coefficients (including factorials in the Taylor convention). Let \(I\) swap \(s_1,s_2\), and \(P^-=(P-IP)/2\). The coordinate change commutes with this swap by (PC1). For polynomials use the Euclidean coefficient norm with angular \(L^2\) or \(H^d\) norms, the latter defined by Fourier weights \((1+n^2)^{d/2}\). Put
\[
       \delta=\max_{0\le l\le K+4}\|(P_l^c)^-\|_{2}.
\]
There is a number \(M_1\ge1\) from the finite bounds such that the coefficient \(H^8\) norms of all \(P_l^c\), \(l\le K+4\), are at most \(M_1\). This uses the transverse derivatives in the charts, the \(\theta\) derivatives of the coefficients of (PC1), and the asserted boundary estimates. The transformed wall is \(s_2=g(s_1,\theta)=\mu s_1^5+O(s_1^6)\).

For a real phase \(P_l=\Re(\zeta P_l^c)\), define \(p_j=[s_1^{j-1}s_2]P_j/j\), a real scalar function on the whole circle. If (PG1) needs its one condition, choose \(\zeta\) on the unit circle to annihilate that functional on \(p_j\). This is possible by real linearity in two scalar phase coordinates and uses just one constant phase, including when the functional already vanishes. If there is no condition take any phase. This choice is used only to prove a lower bound for the **complex** odd polynomials. It need not be the fixed phase in any sampling experiment.

We give the error estimate behind the triangular argument. The homogeneous equations from (PC5) and the true zero trace are
\[
    \Delta_w P_l=-\sum_{q\le l-2} A_{l-2,q}P_q,\qquad
    [s_1^l] P_l(s_1,0)=-\sum_{q\le l-4} B_{lq}P_q .                \tag{PG4}
\]
Empty sums are zero. In the trace each substitution of a factor \(s_2=g\) raises the degree by at least four. The \(B_{lq}\) are multiplication matrices computed by this substitution. The \(A\)'s are matrices of angular operators of order at most two by (PC5), with \(Q=O(w^2)\) there. In particular the non-Laplace part never decreases transverse degree. All operator bounds used below follow by finite Taylor multiplication through \(K+4\), the derivative product rule and the supplied graph bounds. These relations hold on the one-sided jets by smoothness from the physical domain.

For each positive \(l\), the fixed real matrix
\[
            P\longmapsto(\Delta_w P,[s_1^l]P(s_1,0),P^-)
\]
is injective unless \(l=2\bmod 4\). Indeed its first two zero components leave only a multiple of \(\Im w^l\), which is symmetric precisely at the indicated degrees. At a resonant degree \(j\), appending \([s_1^{j-1}s_2]P/j\) gives an injective matrix. The inverse on the range in each case is bounded by the reciprocal smallest singular value of the resulting finite matrix and commutes with angular differentiation.

Suppose that all lower \(P_q\) for \(q<l\) and all odd parts through \(K+4\) have \(H^6\) norms at most \(\eta_0\). At a nonresonant \(l\), (PG4) and the preceding matrix give \(\|P_l\|_{H^4}\le C\eta_0\). At a resonant \(l=j\), writing \(H_j=\Im w^j\), they yield
\[
 \begin{split}
     \|P_j-p_jH_j\|_{H^4}&\le C\eta_0,\\
     \|P_{j+1}\|_{H^2}
       +\left\|P_{j+2}+\frac{|w|^2H_j}{4(j+1)}
                \big(p_j+(p_j''+p_j/4)/b^2\big)\right\|_{H^2}
                                       &\le C\eta_0 .             \tag{PG5}
 \end{split}
\]
Indeed the \(j+1\) equation uses only lower terms than \(j\). In the \(j+2\) equation subtract the indicated symmetric particular solution with zero trace from **ring-pencil** §2. The term remaining from \(P_j\) costs its \(H^4\) error, and the two intervening degrees are nonresonant.

For degree \(j+4\) let \(\mathcal I\) be the monomial right inverse of \(\Delta_w\) used in (PC8). The real-axis trace coefficient of \(P_{j+4}-\mathcal I\Delta_w P_{j+4}\) has \(L^2\) norm at most \(C\eta_0\): its symmetric harmonic part vanishes on that axis at this degree, and the odd part is bounded by the odd part of \(P_{j+4}\) through a fixed matrix commuting with \(I\). In (PG4) this trace expression involves only \(P_q\) with \(q\le j+2\). Replace the lower terms than \(j\) and \(P_{j+1}\) by zero and the other two terms by the displayed approximations of (PG5). The error in \(L^2\) is at most \(C\eta_0\), since at most two angular derivatives are taken. By (PC5)–(PC8) the resulting expression is
\[
             -\frac{j}{4b^2(j+1)(j+3)}\,\mathcal L_j p_j .
\]
In detail, the wall trace is \(-j\mu p_j\). The trace of the particular solution is
\(-[M_0-j M_1/b^2]/[4(j+3)]+M_0/[12(j+1)]\) with \(M_0,M_1\) as in (PC8), here unrelated to our norm constants. Subtracting gives the formula above. In particular the angle-dependent transverse coordinate change has been included. Thus (PG1) bounds \(\|p_j\|_2\le C\sigma^{-1}\eta_0\). In either case we have
\[
                         \|P_l\|_2\le C\sigma^{-1}\eta_0.
\]
The constant here uses only the finite matrices and products just described, \(b\), and \(C_{\rm gap}\).

For \(0\le l\le K\) put \(r_l=\max(\delta,\max_{q\le l}\|P_q\|_2)\). The trace gives \(P_0=0\). The interpolation inequality
\(\|f\|_{H^6}\le\|f\|_2^{1/4}\|f\|_{H^8}^{3/4}\)
follows by Hölder on Fourier coefficients. We can therefore take \(\eta_0=M_1^{3/4}r_{l-1}^{1/4}\). Increasing \(C_1\ge1\) to include \(M_1^{3/4}\) gives
\[
      r_l\le C_1\sigma^{-1}r_{l-1}^{1/4},\qquad
      r_K\le (C_1/\sigma)^{4/3}\delta^{4^{-K}}.
\]
By (PA11) and the angular bound \(\|f\|_\infty\le C_{\rm emb}\|f\|_{H^6}\), with \(C_{\rm emb}^2=\sum_{n\in\mathbb Z}(1+n^2)^{-6}\), one has \(r_K\ge\beta=\min(1,(d_*/(C_{\rm emb}M_1^{3/4}))^4)\). Thus
\[
      \delta\ge d_\sigma=(\beta C_1^{-2}\sigma^2)^{4^K}>0 .       \tag{PG6}
\]
This argument remains valid when the exceptional scalar at one degree is carried by a linear combination whose lower coefficients almost vanish. Merely checking the leading order of two particular quadratures separately would miss that possibility.

## 3. A finite set in the actual common opening

Put \(D=K+4\). Some monomial coefficient of \((P_l^c)^-\), \(l\le D\), has supremum at least \(d_\sigma/\sqrt{D+1}\). Its first angular derivative is bounded by \(M_2\) from \(M_1\) and the circle Sobolev estimate. Use equally spaced angles with spacing at most \(d_\sigma/[2(1+M_2)\sqrt{D+1}]\). At one grid angle the coefficient has modulus at least \(d_\sigma/(2\sqrt{D+1})\).

Let \(L_D\) bound the maximum monomial coefficient of a polynomial of total degree at most \(D\) by its supremum on the tensor grid \(\{1+j/D:0\le j\le D\}^2\). For example use the square of the sum of absolute coefficients of all one-dimensional Lagrange basis polynomials. For a fixed small width \(h\le1\) evaluate at \((s_1,s_2)\) equal to \(h\) times this grid. The Taylor polynomial of the pulled back \(\sqrt\rho\,\mathcal W\) is \(2\sum_{l\le D}(P_l^c)^-\). Rescaling multiplies degree \(l\) by \(h^l\). At one of these points the polynomial has modulus at least
\[
                         \frac{d_\sigma h^D}{L_D\sqrt{D+1}} .
\]
For small fixed \(h\) the entire scaled square is in the common opening with clearance at least \(c_0 h\) in both physical domains. Indeed after (PC1) both \(a,u\) are between \(h/2\) and \(3h\). All radial segments from zero through the square in the transformed coordinates are in the two fluids for positive radial parameter by \(g=O(s_1^5)\) and the same bound after swapping. The two one-sided Taylor remainders therefore cost at most \(C_2 h^{D+1}\) together by the finite field estimates. Take
\[
    h=c_2 d_\sigma,\qquad
    c_2\le\min\left(1,\frac{t_*}{16},
                  \frac1{2(1+C_2)L_D\sqrt{D+1}}\right)
\]
with \(c_2>0\) also small enough for the fixed chart and clearance. The resulting **finite** physical list contains a point with
\[
     |\mathcal W|\ge a_2=
            \frac{d_\sigma h^D}
             {2 L_D\sqrt{D+1}\sqrt{b+1}}                         \tag{PG7}
\]
after shrinking the fixed chart to \(\rho\le b+1\). All the points are accessible by the paths in the next section. The list uses only the local coefficients in (PC1), the finite bounds and the gap. The inequality does not prescribe the nonzero point or the phase of its field.

## 4. Quantitative access to the outgoing sphere

Move a lower bound from (PG7) toward \(Y_0\), then to \(R e_z\). We specify the dependence of the number of steps on the possibly tiny width \(h\). At the same longitude as the point of (PG7), use the straight segment in the physical \(a,u\) variables to \(a=u=h\). Both stay between \(h/2\) and \(3h\), with clearance at least a fixed multiple of \(h\) by the graph and its reflected graph. Continue along \(x=0\) from \(t=\sqrt2 h\) to \(t_*\), using the intervals \([T,\min(2T,t_*)]\) with \(T\) doubling from \(\sqrt2 h\). There the clearance is at least a fixed multiple of \(T\), as on the entire circle \(t=t_*\), \(x=0\) used to reach \(Y_0\).

Take radii \(\kappa h,\kappa T,\kappa t_*\), respectively, with a fixed sufficiently small \(\kappa>0\) so that four times these radii fit the clearances and \(\kappa t_*\le h_c\). At each change enlarge the radius at the same center, then use the common chain of radius \(h_c\) and \(J_c\) steps. Steps within each interval have length at most half its radius. For example the total number of steps is at most
\[
  J=J_c+2+\lceil 10/\kappa\rceil+
      \lceil 2/\kappa\rceil\big(1+\lceil\log_2(t_*/h)\rceil\big)
                    +\lceil 4\pi(b+t_*)/(\kappa t_*)\rceil .       \tag{PG8}
\]
The radii increase toward the outer sphere. Thus moving an upper bound backward as in (PA1) permits every radius change by restriction. With \(M\) the global field bound of **sp16-pc-anchors**, the closed ball of radius \(h_c\) about \(R e_z\) contains a point at which
\[
          |\mathcal W|\ge a_3=2M
                   \left(\frac{a_2}{2M C_{h_c}^2}\right)^{2^J}
                                     \ge e^{-C d_\sigma^{-P_1}}. \tag{PG9}
\]
The last constants exist by (PG7) and the logarithmic number of steps in (PG8). In particular the estimate does not propagate at the smallest scale all the way out.

For efficiency strengthen (PA3) on this larger sphere. The incident plane cancels in the difference of the two total fields since \(p\circ M=p\). The two layer densities of the scattered fields have \(L^1\) norms bounded by \(4\pi T_0 L_q\) each, by (PA5) and its proof. For \(r'\in[R-h_c,R+h_c]\) and each source point \(Y\), the layer kernel at \(r'\omega\) is an analytic function of \(v=\omega\cdot \widehat Y\) for \(|v|\le2\):
\[
       \frac{\exp(i r'\sqrt{1+s^2-2sv})}
                  {4\pi r'\sqrt{1+s^2-2sv}},\qquad s=|Y|/r'.
\]
For \(Y=0\) use a constant. Here \(s\le1/8\), so the real-positive branch at \(v=0\) is bounded away from singularities by \(|s^2-2sv|<0.52\). An upper bound \(C_{\rm lay}\) follows by taking the maximum modulus estimate on that disk, for instance \(e^{2(R+h_c)}/(2\pi(R-h_c))\). Truncate in \(v\) at degree \(L\). On the real sphere the error is at most \(C_{\rm lay}2^{-L}\). Integration gives a polynomial in \(\omega\) of degree at most \(L\) plus an error with \(L^2(S^2)\) norm at most \(C_3 2^{-L}\), \(C_3=\sqrt{4\pi}\,8\pi T_0 L_q C_{\rm lay}\). Thus the orthogonal high spherical harmonic tail has the same upper bound.

At the radius of the point in (PG9) take the first line of (PA3) with \(a=a_3,\ D_s=4(R+h_c)T_0 L_q\) from (PA5). Choose \(L\) the least positive integer with \(C_3 2^{-L}\le s_0/2\). The low-mode and outgoing argument of (PA4) gives
\[
         \|\Pi_{\le L}(F_A-F_A\circ M)\|_2
                 \ge \frac{2\pi s_0}{B_L}=:\mathcal E_0,          \tag{PG10}
\]
where \(B_L\) is the explicit finite sum \(B_s\) of (PA3) with radius \(R\), width \(h_c\), and truncation \(L\). This gives a directly evaluable bound. Since \(s_0\ge c a_3^2\) with adjusted fixed constants, \(L\le C(1+\log^+(1/a_3))\) and \(\log^+ B_L\le C(1+L)\log(2+L)\). Now (PG6) and (PG9) give (PG3), increasing \(C,P\) to cover both the projection degree and the lower bound. The estimate relies on the actual outgoing condition to link near and far modes. It uses no lower information at a remote auxiliary body.

## 5. Finite sign failure and a quantitative reverse condition

For clarity we apply (FS1)–(FS6) of **sp13-finite-signs** to the same wall. Use its local Cartesian chart at \(P\), with quadratic graph and \(C^2\) field bounds from the finite data above. Take \(D_0\) sufficiently large as in that chapter and \(D_1=D_0+1\), \(t_*=(D_1+1)^{-1}\), making the reductions of the earlier sections at the start. The actual schedule shift \(D_{\rm sched}>0\) is unchanged. Choose \(r_{\rm FS}\le\min(h_c,t_*^2/4096)\) and subdivide the fixed common path if necessary. Append paths on the sphere of radius \(R\) to cover every point of the sphere. The new chains have some common fixed length bound \(J_{\rm FS}\) and \(|\mathcal W|\le 2M\), enlarged as required for \(M_{\rm path}\) there. To justify subdivision, consecutive original centers have distance at most \(h_c/2\), so their segment has clearance at least \(7h_c/2\). One may take \(r_{\rm FS}\le h_c/2\). Let \(\mathcal C_{\rm FS}\) be the resulting explicit prefactor of (FS4), and \(m_0\) satisfy (FS1). These quantities are independent of \(\sigma\).

For any single fixed unit observation phase \(\eta\), put \(V=\Re(\eta U_A)\). Recall the actual samples, writing \(n=2^m(2l-1)\), \(l\ge1\):
\[
   X_n^v=P+(D_{\rm sched}+(2n+v)^{1/3})^{-1}
      \left(\cos\lambda_m\,e_z+\sin\lambda_m\,e_y\right),\qquad
        \lambda_m=\pi/[12(m+1)],\quad v=0,1 .
\]
Here the angle notation is that of (FS1), distinct from the spectral parameter in (PC2). Set \(\alpha_m=\pi/(2\arcsin(\cos\lambda_m/\sqrt2))\). On each selected direction \(m\ge m_0\) and its finite list of selected indices, use weak tests
\[
            \partial_x V(X_n^0)\partial_x V(X_n^1)\le0 .
\]
If \(H\ge10^6\) distinct directions each have mass at least \(H\) in successful tests, where each index has mass \(n^{-\alpha_m/3}\), (FS5) and (PG10) require
\[
       H\le \frac{64}3\,2^{J_{\rm FS}}
                    \log\frac{2\mathcal C_{\rm FS}}{\mathcal E_0^2}.
                                                                    \tag{PG11}
\]
There is consequently a **finite** failure test. Choose an integer \(H\ge10^6\) strictly exceeding the right side, use \(m=m_0,\ldots,m_0+H-1\), and in each progression take successive indices until the mass is at least \(H\). This terminates since \(\alpha_m<3\). Any fixed finite prefix can be skipped. Among the selected pairs at least one has a strictly positive product for every fixed phase, with the failing pair allowed to depend on the phase. The conclusion includes the possibility of exact zeros at either endpoint in all the other pairs.

One can make the failure margin explicit without assuming one. For each selected list let \(I_n\) be the closed interval with endpoints \((D_{\rm sched}-D_0+(2n+v)^{1/3})^{\alpha_m}\) and put
\[
   \Delta_{mn}=\prod_{n'\ne n}\ \min_{x\in I_n,\ y\in I_{n'}}
                       \frac{|x-y|}{x+y},\qquad
   R_m=(m+1)^2/256 .
\]
The product is over that direction and is positive by (FS1). With \(M_0=10B\) the physical bound of (FS7), take
\[
          \epsilon_{\rm FS}=
             \min_m \frac{M_0 e^{-H R_m/8}}
                              {4\sum_n\Delta_{mn}^{-1}} >0 .
\]
If every product were at most \(\epsilon_{\rm FS}^2\), then (FS9) would give effective mass at least \(H\) in every direction. Equation (FS5) again contradicts (PG10). This gives a strictly positive computable lower bound on the largest product, although it can be extremely small.

Equivalently, for a family with common geometric priors, a successful count \(H\) forces \(\sigma\le C H^{-1/P}\) by (PG3) and (FS5), with constants enlarged for the bounded initial counts. In particular the physical finite sign demand and a uniform periodic spectral gap cannot persist together. The phase in §2 was a proof variable to eliminate a single periodic coefficient. It has not replaced the fixed sampling phase.

These conclusions are restricted to the actual circular charts and the finite gap (PG1). The proof uses the specified pure incidence to anchor all real phases in §3 of **sp16-pc-anchors**. Reflection invariance of the incident field alone would not give those two normalized lower bounds for a general family of illuminations. No incompatibility of all periodic pencils, and no assertion of uniqueness for general transverse intersections, is made here.
