# Passing from two small full residuals to the true aperture field without an input budget

HM author result. We use the exact domains and signs of ports.md for a fixed legal smooth mirror body. All constants may depend on it. In particular this is no uniform stability assertion for arbitrary degenerating chambers. Use an arbitrary input $a\in L^2(I)$, the solutions with inputs $a,-C_-a$, and write
$$
  t=Ta-\beta,\qquad e=a-C_+ C_-a,\qquad
  h(a)=\tfrac12(C_-a+a),\qquad g(a)=\tfrac1{2i}(C_-a-a).
$$
For a fixed ball $B_R$ containing the body and the filled chamber, let $W$ equal $Z$ on $E$ and $w_\pm$ on their respective chambers. Then
$$
 \|W-U_A\|_{L^2(G_A\cap B_R)}
      \le C_R(\|t\|_{L^2(\Sigma)}+\|e\|_{L^2(I)}).                \tag{J1}
$$
In particular the **infimum** of this sum of residual norms is zero exactly at an actual match. In that case an exact $L^2$ input exists regardless of whether the approximating inputs are bounded. This is a joint statement. It has no implication that the first equation alone has closed range.

For $P$ compactly inset in the open disk $I$ one also has
$$
 \|g(a)-U_A|_P\|_{H^{-2}(P)}
       +\|h(a)-\partial_x U_A|_P\|_{H^{-2}(P)}
       \le C_P(\|t\|_2+\|e\|_2),                                \tag{J2}
$$
where the traces of $g(a),h(a)$ are restricted to $P$ and the negative norm uses compactly supported tests completed in $H^2$. In the geometries of characters.md, §2, on every such nonempty subdisk, for **all** $a$,
$$
 \|t\|_2+\|e\|_2+
          \inf_{|\eta|=1}\|\Re(\eta h(a))\|_{H^{-2}(P)}\ge c_P>0. \tag{J3}
$$
The constant in (J3) can depend on the fixed body, with a uniform version below. In particular allowing arbitrarily large complex controls cannot buy both residuals while imposing evenness in the hidden fluid or suppressing one real component of the derivative on a smaller disk.

## Proof

The positive output equals $-a+e$, so the two positive traces, with $+x$ derivative, are $g(a)+e/(2i),h(a)-e/2$. For every $L^2$ load $b$ supported in $G_A\cap B_R$, take the outgoing Dirichlet solution $V$ in $G_A$ of $(\Delta+1)V=b$. Its local $H^2$ norms up to the genuine smooth wall are bounded by $C_R\|b\|_2$ on fixed larger balls. Indeed truncation with exact outgoing DtN and the Fredholm proof of ports.md give the local energy estimate, followed by interior and smooth boundary regularity. Thus the needed traces on $I,\Sigma$ are bounded, also at their edges by local extension from the smooth true domain and the ordinary trace estimate.

Apply bilinear Green separately on the three pieces to $W-U_A,V$. The sphere terms at infinity vanish by the two outgoing conditions. On the true wall both values are zero. The remaining terms are
$$
 \int_{G_A}(W-U_A)b
   =-\int_\Sigma t V-\int_I\left(\frac{e}{2i}\partial_x V+\frac e2 V\right).
                                                                    \tag{J4}
$$
This is a sum of weak Green identities with the actual $L^2$ conormals on each face. The tested values of the true field cancel across the artificial cuts. Duality proves (J1). If a sequence has both errors tending to zero, $U_A=Z$ on $E$ by (J1) and continuation, giving the match and the exact input of ports.md. For (J2) apply Green to $w_--U_A$ in a short negative cylinder below $P$. Given $\psi\in C_c^\infty(P)$ use $\chi(x)\psi(u)$ and $x\chi(x)\psi(u)$ with $\chi=1$ near zero and vanishing near the bottom. Their Helmholtz loads cost $C\|\psi\|_{H^2}$. This gives (J2). The proof of (C3) works unchanged in this negative norm since the fields converge smoothly on compact subsets there. Triangle inequalities now give (J3).

## A uniform version

One may keep the varying graphs of (C3) and fix the geometry in collars of the inner lip, keeping $\bar I$ uniformly clear of any other true wall there. Assume the true exterior has a fixed smooth wall chart and a fixed fluid side in those collars. Keep $\bar I$ away from other walls throughout the disk interior on compacts, as is automatic in the positive graph setting for a sufficiently close graph with the fixed collar. Then $C_R$ in (J1) is uniform if the $\Sigma$ norm of $t$ is replaced by
$$
 \|t\|_{\Sigma,*}=\sup_{\substack{\varphi\in H^1_0(B_{R+2})\\ \|\varphi\|_{H^1}\le1}}
          \left|\int_\Sigma t\varphi\right|
$$
with a fixed margin between $\bar\Sigma$ and the outer ball. This norm is finite for each surface by the trace estimate. No control of the area of a changing exposed sheet is built into the assertion. For graphs with fixed Lipschitz charts on that face the ordinary $L^2$ norm also suffices.

Indeed the proof of (U1) in dilation.md applies to $V$ with loads of norm at most one. In a hypothetical normalized sequence the loads tend to zero in $L^2$, the imaginary flux tends to zero by Cauchy–Schwarz and all extra energy tests cost $o(1)$ by the normalized $L^2$ bound on the original or dilated functions. The enclosing sphere and the annuli where one uses smooth convergence can be chosen beyond the load ball. In free subregions meeting the loads, weak passage to the homogeneous equation suffices, with strong local $L^2$ convergence. Thus the zero extensions have uniform local $H^1$ bounds. A cutoff of that extension controls the first term of (J4). The other two traces of $V$ are bounded by interior estimates and the fixed smooth chart estimates along the lip. Now (J1)–(J3) follow uniformly as above. One can choose a smaller fixed $P$ below which the short cylinder is in $Q_-$, as in the mirror graph construction where $g>F$ in the hidden disk before perturbation, with fixed clearance on that subdisk.

The character term in (J3) is a genuine extra assumption for the exclusion. With a nonzero two-phase derivative permitted, the proof leaves the original question open.
