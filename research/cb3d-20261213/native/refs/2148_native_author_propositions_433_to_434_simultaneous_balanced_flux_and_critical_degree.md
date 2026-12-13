# Proposition 433. Simultaneous extension of all balanced fluxes through the actual nonzero regions

## statement

In the setting of Proposition 430, let \(\mathcal H\) be a separable Hilbert space, real or complex. Write \(\alpha_i\) for arbitrary \(\mathcal H\)-valued measures on the wall and zero set, with
\[
                    |\alpha_i|\le|\mu_i| .
\]
Here the sign convention is that of the distributional divergence after zero extension. On the unbounded end fix a smooth divergence-free \(\mathcal H^3\)-valued field \(F\), with \(|F|\le R_k\) there. Impose the balances
\[
 \alpha_i(\mathbb R^3)=0\quad (i\ne0),\qquad
 \alpha_0(\mathbb R^3)=\int_{|x|=s} F\cdot\nu\,dS
\]
for a sufficiently large sphere and its radial normal. There is a finite \(\Lambda\) depending on the physical field and on where the end begins, independent of the Hilbert space and the specified data, such that one can realize **all** these fluxes at once. There exist fields \(Y_i\) on \(V_i\) satisfying
\[
 \operatorname{div}({\bf1}_{V_i}Y_i)=\alpha_i,\qquad
 |Y_i|\le R_\Lambda,\qquad Y_0=F\quad\text{outside a fixed ball}.
\]
In particular, when the flux measures are opposite on each shared face, the sum is divergence-free in the entire fluid. No additional conditions are imposed around the critical sets.

One can take \(\mathcal H=L^2(S^2,d\theta/(4\pi))\) and prescribe the genuine end
\[
               X_\theta=e^{-ik\theta\cdot x}(\nabla U+ik\theta U).
\]
In this case there are even data of full allowed norm almost everywhere on the charged faces, different from the physical data and with all balances, giving a solenoidal field in the fluid with precisely the same end. The assertion concerns divergence and size. It imposes no Helmholtz equation on the extension.

## proof

For a bounded region put \(s_i=0\). Choose a radial smooth cutoff \(\eta\) zero inside a remote ball containing the zero set, one beyond a larger ball, with transition where \(F\) is given and \(\rho\) bounded below. Take \(s_0=\nabla\eta\cdot F\), so \(\operatorname{div}(\eta F)=s_0\) on space and \(\beta_i=\alpha_i-s_i\,dx\) has total mass zero for every \(i\). All the supports of \(\beta_i\) are in a fixed ball.

For compactly supported smooth \(\mathcal H\)-valued tests \(h\) of finite-dimensional range use the real scalar product, with the complex space regarded as real. Write \(h_i\) for the pin mean. As in (430.5), choose a nonnegative compact cutoff \(\chi\le1\) equal to one near the supports and with derivative on a remote bright annulus. Then
\[
\begin{split}
 \left|\int (h,d\beta_i)\right|
 &\le \int \chi |h-h_i|\,dm_i+
          \int_{V_i}|h-h_i|\,|s_i|\,dx\\
 &\le \int_{V_i}\chi|\nabla\rho|\,|\nabla h|\,dx
       + C\int_{V_i\cap B_R}\rho\,|h-h_i|\,dx\\
 &\le \int_{V_i\cap B_{R'}}(\chi|\nabla\rho|+C' w)|\nabla h|\,dx,
                    \qquad w=\rho^2/R_1 .
\end{split}                                                        \tag{433.1}
\]
Indeed the proof of (429.1) applies without change to Hilbert-valued tests, by integrating the norm of the derivative on segments and using the triangle inequality in every mean comparison. The smooth norm regularization in the measure test has derivative bounded by one. Apply (429.1) to \(h\) in the one region and zero in all the others. The larger ball \(B_{R'}\) is fixed, and no bound depends on the dimension. The derivative of \(\eta\) and the bound on \(F\) control the term from \(s_0\).

By (433.1) the prescription \(\nabla h\mapsto-\int(h,d\beta_i)\) on the gradients defines a norm at most one functional in \(L^1\) with measure \((\chi|\nabla\rho|+C'w){\bf1}_{V_i\cap B_{R'}}dx\). Extend by Hahn-Banach. Its restriction to \(L^2\) of this finite measure has a Riesz representative, of norm at most one pointwise by testing on the set where the bound fails against that representative. Multiplying by the measure density gives an ordinary field with divergence \(\beta_i\), zero outside the indicated set. Add \(\eta F\) on \(V_0\). All vector equalities follow by testing with constant Hilbert directions times scalar tests.

Outside the fixed ball the required bound holds for \(\Lambda\ge k\). In the ball, wherever \(\eta\ne0\) the added term is bounded by \(C''w\) because we are in a bright annulus or beyond. Elsewhere the existing bound is \(|\nabla U|+C'w\). Use \(R_\Lambda-|\nabla U|\ge\Lambda w/2\) for \(\Lambda\ge1\). This proves the extension. Necessity of the balances follows by testing with compact cutoffs equal to one on the supports and evaluating the far flux.

For the physical example, the divergence of \({\bf1}_{V_i}X_\theta\) is \(e^{-ik\theta\cdot x}\mu_i\), by the product rule for the Lipschitz \(U_i\). Its uncut norm in the angular Hilbert space is \(R_k\), by averaging \(\theta\). Let \(T\) be any unitary on that space fixing the end flux vector. Replace every angular measure by \(T(e^{-ik\theta\cdot x}\mu_i)\), acting on the angular variable, and leave the end unchanged. This preserves the balances, the face cancellations and the norms. For example use minus the identity on the orthogonal complement of the end flux vector and the identity on its span. The vectors \(\theta\mapsto e^{-ik\theta\cdot x}\) at distinct points are never proportional, since their ratio is a nonconstant continuous function on the sphere. Thus the replacement changes the data on a genuine positive-area disk of nonzero pressure. It is an extension of the fluxes only and does not have the required pointwise angular phase of a physical pressure.

# Proposition 434. Sharp angular degree of the physical flux at the critical norm

## statement

Take the actual own exterior \(G\) and the family
\[
 X_\theta=e^{-ik\theta\cdot x}(\nabla U+ik\theta U),\qquad
 \|X\|_{\rm ang}^2=\fint_{S^2}|X_\theta|^2\,d\theta=R_k^2 .
\]
Suppose \(Y\) is solenoidal in \(G\) in each angular direction (distributionally for almost every direction), agrees with \(X\) outside a ball, and has locally square integrable angular norm up to the wall. If \(e^{ik\theta\cdot x}Y_\theta(x)\) is affine in \(\theta\), then
\[
 \int_G(\|Y\|_{\rm ang}^2-R_k^2)\,dx
                       =\int_G\|Y-X\|_{\rm ang}^2\,dx .               \tag{434.1}
\]
No flux condition at the wall is needed. Thus \(Y=X\) if the left side is nonpositive. This includes arbitrary angular families satisfying full Gram domination almost everywhere in \(x\), meaning
\[
 \left|\fint_{S^2}Y_\theta(x)g(\theta)\,d\theta\right|
       \le\left|\fint_{S^2}X_\theta(x)g(\theta)\,d\theta\right|
               \quad\text{for every }g\in L^2(S^2;\mathbb C).
\]

In **every** nonempty open fluid patch, compactly supported changes of the family with angular degree at most two after demodulation can strictly lower the squared angular norm on an open set without increasing it anywhere. Degree at most four suffices even for \(|Y_\theta|\le|X_\theta|\) **in every individual direction**, with strict decrease for almost every direction throughout the change region in the sense of full product measure there. Both constructions preserve divergence, all wall data and the whole end. These are tests of flux criteria and give no new physical solution.

## proof

Write \(Y_\theta=e^{-ik\theta\cdot x}(A+ik B\theta)\), with \(B\) a complex matrix field. The divergence identity reads
\[
 \operatorname{div}A+ik\theta\cdot(\operatorname{div}B-A)
                                      +k^2\theta^T B\theta=0,
\]
where divergence acts on columns. This is a polynomial identity on the sphere after testing in \(x\), hence the symmetric part of \(B\) is \(sI\) with \(s=\operatorname{tr}(B)/3\). Write \(B=sI+K\), \(K^T=-K\). Then
\[
        A=\nabla s+\operatorname{div}K,\qquad
        (\Delta+k^2)s=0
\]
since the double divergence of a skew matrix is zero. On the end \(s=U\), so \(s=U\) on the whole connected exterior. In particular \(C=\operatorname{div}K=A-\nabla U\) is divergence-free and belongs to \(L^2(G)\) with bounded support, possibly reaching the wall. Thus \(\int_G\nabla\bar U\cdot C=0\) by testing against a cutoff times \(\bar U\), which has zero wall trace. Averaging in \(\theta\), the cross term from \(U I\) and \(K\) vanishes by the trace, while all linear terms in \(\theta\) have mean zero. This proves (434.1).

Under full Gram domination the map taking the \(X\) integral to the \(Y\) integral is well-defined on the range and extends to a contraction of \(\mathbb C^3\) by zero on its orthogonal complement, for almost every fixed \(x\). Hence \(Y_\theta=Q X_\theta\) there for an angularly independent contraction \(Q\). This proves the affine property and the pointwise angular norm bound. Measurable affine coefficients can just be obtained by taking angular moments of the demodulated \(Y\).

For the converse tests write \(U=u+iv\) and \(P=\nabla u\times\nabla v\). This analytic vector does not vanish on any open patch identically. Otherwise it vanishes throughout \(G\). At a wall disk of nonzero \(q\), in normal distance \(t\) the normal derivatives are \((\Re q,\Im q)+O(t)\) and the tangential derivatives are \(t(\nabla_M\Re q,\nabla_M\Im q)+O(t^2)\). Thus vanishing of \(P\) forces \(\Im(\bar q\nabla_M q)=0\) there, contradicting the nonconstant argument in Proposition 428. Choose a small compactly contained ball inside the prescribed patch on which \(|P|\) is bounded below. Choose real smooth \(\chi\) supported in that ball, positive on its interior. Direct calculation gives
\[
 \operatorname{curl}X_\theta=-2ik\theta\times X_\theta,\qquad
 L_\theta=\Re(\overline X_\theta\cdot\operatorname{curl}X_\theta)
                                           =-4k\theta\cdot P .
\]
Indeed the cross terms involving \(ik\theta U\) vanish in the scalar triple product with \(\theta\).

For \(m=1,3\) set
\[
 W_\theta=\operatorname{curl}(\chi^2 L_\theta^m X_\theta),
                   \qquad Y_\theta=X_\theta-\epsilon W_\theta .
\]
The curl preserves the required divergence equation for \(Y\). The demodulated \(W\) has degree at most \(m+1\), since \(\theta\times(\nabla U+ik\theta U)=\theta\times\nabla U\). For a real scalar gradient the cross product with it is skew-Hermitian. Consequently
\[
 |Y_\theta|^2-|X_\theta|^2
     =-2\epsilon\chi^2 L_\theta^{m+1}+\epsilon^2|W_\theta|^2,
 \qquad |W_\theta|\le C|\chi|\,|L_\theta|^{m-1}.
\]
The estimate uses only bounded derivatives in the chosen ball, with the exponent zero understood as one. For \(m=1\) the average of \(L_\theta^2\) is \(16k^2|P|^2/3\), uniformly positive there. A single small positive \(\epsilon\) works for the angular average. For \(m=3\) the squared error bound contains \(\chi^2 L_\theta^4\) itself, giving the individual inequalities with strictness when \(\chi L_\theta\ne0\), hence almost everywhere in the indicated product. These fields use the same actual incident wave in the definition of \(X\).

For two distinct equal-column obstacles the two affine families agree on the end. Their zero extensions generally have nonzero divergence on different wall disks. On the unbounded joint fluid they already agree. The connected domain in the rigidity assertion cannot be replaced by the union of the fluids across a charged wall without accounting for the divergence there.
