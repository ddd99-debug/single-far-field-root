# NVP56-8. A genuine low-order absolute-pressure excess despite convergence of the full pure far field

NVP56-7 varies the six-test combination by third derivatives. Here the detector is just the original $P=1$ in N458, computed with each true total field $U_n$ and its own $v_n=(\partial_z-ik)U_n$. An independent construction produces a positive excess directly in
\[
           \mathcal P_D=\int_{\Gamma_D}|\nu_z|\,|q_D|^2\,dS .
\]
For every legal axial $A$ and prescribed pure plane, there are legal axial $\overline A\subset A_n$ with displacements tending uniformly to zero and uniformly arbitrarily small chosen Lipschitz bound, such that the full far fields converge in every angular smooth norm, but
\[
 \liminf_n\mathcal P_{A_n}>\mathcal P_A,\qquad
 \liminf_n M_{1,A_n}(t)\ge M_{1,A}(t)+c t
                                \quad\text{for every fixed }t>0       \tag{1}
\]
for one $c>0$. The cubic coefficients converge to the original one. No uniform curvature bound is used or claimed. The positive gap can depend on the chosen small Lipschitz bound. This is a countertest for continuity of a proposed pressure transfer, not an equality of far fields.

## 1. Geometry and the true exterior estimate

Choose a small fixed $\epsilon>0$ below the fixed-domain perturbation threshold specified below. There is a positive-radius meridian patch on which $|\nu_z|<\epsilon/100$, $|\tau_z|>9/10$, and $q=q_A$ is nonzero. Indeed opposite axial normals occur and the positive-radius profile is connected, and $q$ cannot vanish on an open patch by Cauchy uniqueness. Take a small relatively open annular patch $P$ there, put $J=\int_P|q|^2\,dS>0$, and take $0\le\chi\le1$ smooth compactly supported on it, axial, with $\int_P\chi|q|^2\ge J/2$. In old meridian arclength $s$ put
\[
       \delta_n=n^{-2}+\epsilon n^{-1}\chi(s)(1+\cos(ns)).
\]
Use the same normal graphs and collar diffeomorphisms as in NVP56-7. These are genuine smooth strictly larger obstacles and all original topological conditions persist. With the cutoff fixed and $n\to\infty$,
\[
       \delta'_n=-\epsilon\chi\sin(ns)+o(1)
\]
uniformly. All constants multiplying $\epsilon$ in the following estimates can be taken independent of the chosen patch and cutoff. Terms tending to zero may depend on them. One may choose the patches within a single fixed positive-radius neighborhood of a point with $\nu_z=0$.

Let $V_n=U_n-U$ on $G_{A_n}$. It is truly outgoing and its boundary data are $g_n=-U|_{\Gamma_{A_n}}$. After pullback to the old wall the data have $L^2$ norm $O(1/n)$ and bounded $H^1$ norm by Taylor expansion, with derivative $-q\delta_n'+O(\|\delta_n\|_\infty)(1+|\delta_n'|)$ along the meridian. Consequently the pulled-back $H^{1/2}$ norm tends to zero by interpolation, and
\[
 \|\nabla_{\Gamma_{A_n}}g_n\|_2\le C\epsilon\sqrt J+o(1).
\]
The induced area and tangent norms are uniformly equivalent because $\|\delta_n'\|_\infty\le 2\epsilon$ eventually.

On any fixed large truncation $B_R$ one has
\[
               \|V_n\|_{H^1(G_{A_n}\cap B_R)}=o(1).
\]
To justify uniformity under the roughening walls, impose on the outer sphere the exact outgoing Dirichlet-to-Neumann operator and use the variational problem on the bounded truncation. On the original fixed domain the operator on $H^1$ with zero inner trace is invertible. Indeed the exterior spherical operator has multipliers $k(h_\ell^{(1)})'(kR)/h_\ell^{(1)}(kR)=-(\ell+1)/R+O(1)$ for large $\ell$, by the fixed-argument spherical Hankel asymptotic, giving the Gårding inequality and Fredholm property by compactness of the lower-order terms. An element of the kernel extends to an outgoing solution with zero obstacle data and vanishes by exterior uniqueness. Pulling the varying problem to the old truncation changes the gradient and volume coefficients in $L^\infty$ by $O(\epsilon)+o(1)$ and leaves the outer operator unchanged. This changes the operator norm from $H^1$ to its dual by that amount. A Neumann series at sufficiently small fixed $\epsilon$ gives a uniform inverse. Lift the inner $H^{1/2}$ traces with the fixed trace right inverse to obtain the assertion. Local interior estimates and an outgoing representation on a fixed surrounding sphere give smooth convergence of all far coefficients and all derivatives on compact sets strictly exterior to $A$.

There is also a uniform estimate for the Neumann data of this difference. Take a fixed smooth vector field $X$ equal to the old normal extended constantly on normals in a collar and vanishing outside a larger collar. On each new wall $X\cdot\nu_n\ge1/2$. Use the divergence of
\[
  2\Re\big((X\cdot\nabla\bar V_n)\nabla V_n\big)
             -X(|\nabla V_n|^2-k^2|V_n|^2) .
\]
All second derivatives cancel by the Helmholtz equation and the remaining volume integral is bounded by $C\|V_n\|_{H^1}^2=o(1)$. Its flux in the direction $\nu_n$ is bounded below pointwise by $c_0|\partial_{\nu_n} V_n|^2-C|\nabla_{\Gamma_{A_n}}g_n|^2$, by decomposition into normal and tangent components and completion of squares. The fluid normal is the negative but the absolute integrated flux is $o(1)$. Therefore
\[
       \|\partial_{\nu_n}V_n\|_{L^2(\Gamma_{A_n})}
                         \le C\epsilon \sqrt J+o(1).                 \tag{2}
\]
Moreover the pullback of $\partial_{\nu_n}V_n$ **times the area Jacobian** converges weakly to zero in the old $L^2$. Against any smooth old test, extend that test constantly on normals with a collar cutoff, and integrate the original equation by parts. The boundary pairing is $o(1)$ by the $H^1$ bound. Then use (2), uniform equivalence of areas, and density.

## 2. The absolute sign cannot cancel on this patch

On the new patch the true pressure satisfies
\[
       q_n=\partial_{\nu_n}U+\partial_{\nu_n}V_n
                    =(\nu_n\cdot\nu)q+\partial_{\nu_n}V_n+O(1/n).
\]
Since $\nu_n\cdot\nu=1+O(\epsilon^2)+o(1)$, (2) gives $\|q_n-q\|_{L^2(P)}\le C\epsilon\sqrt J+o(1)$ after pullback. Also $|(\nu_n)_z|\le C\epsilon+o(1)$ there. Hence replacing $|q_n|^2$ by $|q|^2$ in the varying absolute-pressure integral on this patch costs at most $C\epsilon^2 J+o(1)$.

For the normal graph the vector area element is
\[
  \nu_n\,dS_n=
     \left(1+\delta_n\nu_\rho/\rho\right)
      \big[(1+\kappa\delta_n)\nu-\delta_n'\tau\big]\,dS
\]
on the patch. Thus the limit inferior of the new patch integral is at least
\[
    \frac{2\epsilon}{\pi}\int_P\chi|\tau_z||q|^2\,dS
          -\frac{\epsilon J}{100}-C\epsilon^2J ,
\]
using the average of $|\sin(ns)|$. The old patch integral is at most $\epsilon J/100$. The gain is strictly positive for sufficiently small fixed $\epsilon$, since $\int_P\chi |q|^2\ge J/2$. Outside $P$ the displacement is just $n^{-2}$, the Jacobian converges uniformly to 1, and the pulled-back pressure converges weakly to $q$ by (2) and the subsequent weak convergence. Weak lower semicontinuity with weight $|\nu_z|$ gives no loss in the rest of the wall integral. This proves the first part of (1).

For the second part, use $M_{1,D}(t)$ in N458 before splitting the common zero mass. Its boundary term is exactly $(\pi/2)t\mathcal P_D$. On any compact subset strictly outside $A$, $f_n,g_n,v_n$ converge smoothly and the positive measures $\sigma_{f_n}$ converge vaguely to $\sigma_f$ by the distributional definition, with locally bounded mass. Thus the interior nonnegative term has limit inferior at least the old term, first with smooth compact spatial cutoffs, then by exhaustion and Fatou in $\alpha$. This proves (1) including possible zero sheets. The cubic coefficient convergence follows from NVP56-1 and the already established far convergence.

The sequence preserves the incident wave exactly but only approximates the outgoing far data. Any attempted conclusion for exact equality still requires information beyond such a continuous comparison.