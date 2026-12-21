# First correction for a narrow pulse at a variable trial field

## 1. The local assertion

Use **arc-design**, **arc-multiplier**, **arc-low**. Keep \(L=24\) and write
\[
      r\in4\mathbb N,\quad r\ge128,\quad a=r/2,\quad
      p=r+4,\qquad D=p+14=r+18,\qquad \beta=1/2,\ 1/4 .
\]
Here \(a\) is an exponent. Use \(X=(A,U)\), \(d_*=|X|\), and the dephased chart. At fixed values of all previously chosen widths, including any ordinary (B6) columns of the current block, let \(H\) be the displacement with wall vanishing \(O_{23}\) and let \(\mathcal V\) be the trial of (B17). In particular
\[
           H\in\mathcal B^p,\qquad
           \mathcal V\in\mathcal B^{p+1},\qquad
           \mathcal V-V=O_{24},\qquad V=O_2 .                     \tag{P1}
\]
The common maximum in (B7) is at least \(D\). The estimates below are uniform on bounded sets of these spaces with the coordinate Jacobian bounded away from zero, taking the chart small as in (B17). They hold also for one derivative of these inputs, with variations obeying their linear vanishing conditions. No equation for the trial \(\mathcal V\) is assumed.

For fixed smooth profiles \(f,g\) compactly supported inside \((1,2),(3,4)\) respectively, set
\[
   \phi(t,\theta)=f(t)\cos\theta+g(t)\sin\theta,\qquad
   H_1=\delta^a\frac U{P(U)}
            \phi(U/\delta,\theta)\gamma(A/\delta).                \tag{P2}
\]
Take the real cutoff \(\gamma\) of (B6), equal to one near zero. Let \(L_z\) denote the unshifted dephased form operator used in (B17) with any already present smooth base changes. Denote its local form operator after the direct shift by \(L_z-K_H\). The derivative \(K'_H\) below holds that base fixed. Locally the base is exactly (AR5) in the dephased basis up to smooth flat coefficient errors with bounded derivatives through any required fixed order. Thus finite parameters or flat base smoothing can vary in bounded sets of these norms. The effect of *changing* the smoothing on inserting the pulse is treated separately in the full equation.

There are finitely many real linear conditions on each of \(f,g\), independent of all the trial functions, with the following property. One may impose any additional fixed finite linear conditions. Work with bounded amplitudes in any fixed finite collection of the resulting profiles. There exists a smooth zero-bottom field \(Z_1\), supported in
\[
              \delta^{1+\eta}\le d_*\le\delta^{1-\eta},
                \qquad \eta>0\text{ fixed at this block},
\]
such that as \(\delta\downarrow0\)
\[
      \|(L_z-K_H)Z_1-K'_H[H_1]\mathcal V\|_{C^{D-2,\beta}}
                            =o(1).                               \tag{P3}
\]
Use the strong differential expressions in the chart for this estimate, extended by zero outside the collar. The estimate holds in \(C^1\) of all inputs and finite amplitude parameters on the stated sets. The same proof works for any fixed number of such parameter derivatives, interpreting the estimates on bounded differentiable families. For fixed \(\delta\), \(Z_1\) uses only finitely many transverse jets of the old trial and shape, with smoothings in the angle. It is linear in the trial and has **all** seam jets zero. Thus it introduces no new low-order jet projection.

Use \(C^{j,\beta}_{\rm sc}\) on a region of diameter comparable to \(\delta\) to mean \(\delta^\ell\) times derivatives of order \(\ell\le j\) and \(\delta^{j+\beta}\) times the top Hölder seminorm. We can take the supremum on such balls over any indicated region. On the support of \(H_1\) and fixed small rescaled neighborhoods of it we have
\[
 \begin{split}
       \|Z_1\|_{C^{D,\beta}_{\rm sc}}&\le C\delta^{a+1},\\
       \|Z_1-\mathscr L H_1\|_{C^{D,\beta}_{\rm sc}}
                                     &\le C\delta^{a+23}.         \tag{P4}
 \end{split}
\]
Here \(\mathscr L H_1=R_C K'_0[H_1]V\) is the **true central** material response of (B17). For the whole support, if \(R=d_*/\delta\), we will also have
\[
      \|\partial^j Z_1\|_{0,\beta;\,\mathrm{ball}}^*
           \le C\delta^{a+1-j}
                    (1+R+R^{-1})^{-3D},\qquad 0\le j\le D .      \tag{P5}
\]
One may use balls of radius \(\min(d_*,\delta)/16\) in this estimate and the star with that radius, as in (B7). The same derivative statements in the inputs apply to (P4)–(P5). The proof follows.

## 2. A half-plane inverse with finite linear restrictions

For \(x=(y,t)\), \(y\ge0\), write \(R=|x|\). A profile has decay of order \(B>0\) if on every half-annulus of radius \(R\) all its derivatives of each fixed order \(j\), multiplied by \(R^j\), are bounded by constants times \(\min(R^B,R^{-B})\). All profiles used here are smooth off \(x=0\) up to the straight boundary. For a source \(F\) of decay order at least \(B+6\), \(B\) a positive integer, solve \(\Delta_x w=F\), zero on the straight boundary, by the difference of the two logarithmic kernels
\[
       G(x,z)=\frac{1}{2\pi}
                        \big(\log|x-z|-\log|x-\bar z|\big)
\]
with \(\bar z\) the reflection in \(y=0\). Impose
\[
       \int z^\nu F(z)\,dz=0,\qquad
       \int \partial_x^\nu G(0,z) F(z)\,dz=0
                        \quad (|\nu|\le B) .                       \tag{P6}
\]
Use real two-variable multi-indices. All integrals converge absolutely. The solution has decay order at least \(B\).

Indeed at \(R\ge1\) expand the kernel on \(|z|\le R/2\) in \(z\) through degree \(B\). The constant logarithms cancel. The remainder is \(O((|z|/R)^{B+1})\). By the first moments the polynomial terms equal negative tail integrals, bounded by \(C R^{-B}\) from the decay of \(F\). On \(|z|>R/2\) use \(z=R z'\), so the only local singularities are integrable logarithms and the far tail is integrable. This gives the asserted outer bound. At \(R\le1\) use the expansion in \(x\) for \(|z|>2R\) with remainder \(O((R/|z|)^{B+1})\), and the second moments. The omitted small ball is treated by the same rescaling. This gives the inner bound. Higher derivatives follow by rescaling slightly larger annuli and using the interior and flat Dirichlet estimates for the Laplacian. This proof needs only finitely many restrictions for any chosen \(B\), irrespective of the derivative order used on annuli.

We apply this construction a finite number of times to templates linear in **one** of the two input functions of (P2). Whenever a new source is formed from previous templates, (P6) adds only finitely many linear conditions on the already restricted vector space of inputs. The result is a real subspace of finite codimension in the original test-function space, separately in the two support intervals. For complex expressions take real and imaginary parts. There is no need to assume that all these new conditions are Laurent moments of the original input. The bounds for any particular finite-dimensional space of chosen profiles, with derivatives in their amplitudes, follow by linearity.

## 3. Scaled Taylor calculation

Here are detailed order and remainder choices. We may use
\[
       J=a+20,\quad M=10^4 D^3,\quad
       \eta=(100 M)^{-1},\quad Q=10^4 M D .
\]
The large orders are only to avoid optimizing finite restrictions. In particular \(J+6<p\) and \(a+J+2=r+22\). In this section scale only the transverse variables \(X=\delta x\), with \(\partial_\theta\) left unscaled in formal expansions. In estimates use the derivatives \(\nabla'=(\partial_y,\partial_t,\delta\partial_\theta)\) and their Hölder norms on fixed-size balls in this metric or on balls of radius \(R/16\) when \(R<1\). Thus the estimates are ordinary fully scaled norms, including the smaller-ball version at the inner end. Work on
\(\delta^\eta\le R\le\delta^{-\eta}\), allowing factors two on either side.

We record precisely how to use rough input coefficients in a formal expansion. For a scalar \(B\in\mathcal B^p\), replace it by
\[
    \sum_{|\nu|\le J+2} X^\nu\, S_\delta B_\nu(\theta),
        \qquad B_\nu(\theta)=\partial_X^\nu B(0,\theta)/\nu! ,     \tag{P7}
\]
where \(S_\delta\) is convolution on the circle by a periodized Schwartz kernel at scale \(\delta\), with Fourier cutoff equal to one near zero. For \(\mathcal V\) we can use the same formula since it has at least this regularity. The angular jets \(S_\delta B_\nu\) are bounded through \(p-|\nu|\) ordinary angular derivatives with Hölder exponent \(\beta\). Beyond this, each extra angular derivative costs at most \(C_j\delta^{-1}\) per order with the scaled Hölder norm. Thus every such coefficient, differentiated in the angle an additional fixed \(l\) times with \(|\nu|+l\le p\), has uniformly bounded scaled angular derivatives up to every fixed order.

In scaled derivatives through \(D\), with the scaled Hölder estimate on the stated balls, the error of (P7) is bounded by
\[
           C\delta^{J+3}(1+R+R^{-1})^{4D}.                        \tag{P8}
\]
For a direct verification, for derivatives through \(p\) take a Taylor polynomial in all three coordinates at \(X=0,\theta=\theta_0\), centered at the angle of the ball, through degree \(p\). On the scaled ball the differentiated remainder costs \(C\delta^{p+\beta}(1+R)^{p+1}\), including the scaled Hölder bound. Comparing the polynomial with (P7), the terms of transverse degrees \(\le J+2\) have their angular polynomial parts unchanged by the convolution. The angular remainder after convolution and scaling costs \(C\delta^{p+\beta}(1+R)^{J+2}\), by Taylor subtraction in the kernel, also for higher scaled angular derivatives. The omitted higher degree terms cost at most \(C\delta^{J+3}(1+R)^{p+1}\). For derivatives above \(p\) of the actual field use (B7), giving an additional bound by \(C\delta^{p+\beta}R^{p+\beta-j}\) in scaled order \(j\), with the small-ball seminorm. The polynomial of total degree \(p\) has zero derivatives there. These bounds prove (P8), using a periodic lift or a rapidly decaying tail for the angular convolution. They apply also to one derivative in the input.

Multiply both differential expressions in (P3) by the same sign so the unshifted transverse principal part is \(+\Delta_X\). After multiplying by \(\delta^2\), their expansions have the forms
\[
 \begin{split}
    \mathcal P_\delta&=\Delta_x+\sum_{\ell=1}^J
                                    \delta^\ell P_{\ell,\delta}
                                   +\mathrm{error},\\
    \mathcal S_\delta&=\delta^{a+1}\sum_{\ell=0}^J
                                 \delta^\ell F_{\ell,\delta}
                                   +\mathrm{error}.
 \end{split}                                                        \tag{P9}
\]
Here \(\mathcal P_\delta\) acts on the scaled unknown, and \(\mathcal S_\delta\) is the scaled source \(K'_H[H_1]\mathcal V\). The coefficients of \(P_{\ell,\delta}\) and \(F_{\ell,\delta}\) are finite sums of angular coefficients times polynomials of \(x\), with derivatives of the fixed profiles and cutoff also present in \(F_{\ell,\delta}\). The \(F_{\ell,\delta}\) are supported in a fixed compact half-annulus. The operators \(P_{\ell,\delta}\) have order at most two and use **ordinary** angular differentiation. The degree in \(x\) of each polynomial coefficient is at most \(4D\).

We detail the bookkeeping in (P9) to specify which coefficient regularity is used. In scaled coordinates the derivative of the direct shift has entries built from \(\partial_x(H/\delta)\) and \(\delta\partial_\theta(H/\delta)\), where \(\partial_x\) acts on the pair \(x=(y,t)\). The inverse and Jacobian use only these first derivatives and a denominator \(1+H_A\). The form coefficients are smooth functions of these entries and the reference coefficients evaluated at \(\delta x+(H,0)\). Write the divergence outside these coefficients with derivatives \(\partial_y,\partial_t,\delta\partial_\theta\). Dephasing replaces the latter by \(\delta(\partial_\theta+i)\). Lower-order form terms receive the appropriate one or two additional powers of \(\delta\). This follows also by pulling back (AR5) in the weak form. The difference of the smooth base coefficients from their analytic comparison is flat, so it has arbitrarily high order in this calculation. By (P1) the first possible order involving \(\partial_x(H/\delta)\) is 22. In the source variation replace one coefficient variation by that of
\[
       H_1/\delta=\delta^{a-1}
          \frac{\delta t}{P(\delta t)}\phi(t,\theta)\gamma(y).
\]
The quotient is analytic at zero. The remaining trial factor is \(\mathcal V/\delta^2\), starting in degree zero. This accounts for \(\delta^{a+1}\) in (P9), including derivatives falling on the shift or trial factors. In the first and second expansions respectively the components \(H/\delta,\mathcal V/\delta^2\) of the Taylor substitutions have nonnegative power degrees \(|\nu|-1,|\nu|-2\). Every unscaled angular derivative or angular derivative applied to a coefficient costs one power of \(\delta\). Terms of additional power \(\ell\) therefore use angular jets of (P7) with the sum of transverse degree and ordinary angular differentiations on each such jet at most \(\ell+2\). If an operator acting on the unknown expends \(j\) unscaled angular derivatives on it, \(j\le\ell\). The polynomial degree bound follows by counting the underlying powers of \(X\) in these products. Each positive degree from \(H/\delta\) has polynomial degree at most twice its power degree, with a reduction if differentiated in \(x\). The single trial factor costs at most two extra degrees. The bounded smooth coefficients admit the same finite Taylor expansion by the product and chain rules. These facts prove the claimed finite form and the derivative bounds for the angular coefficients.

For use below one may bound the discarded errors in the source, in the scaled \(C^{D-2,\beta}\) norm, by
\[
             C\delta^{a+1+J+1}(1+R+R^{-1})^{M/2}.               \tag{P10}
\]
For the operator the analogous bound is
\(C\delta^{J+1}(1+R+R^{-1})^{M/2}\) when applied to a fixed smooth template with bounded rescaled derivatives through \(D\) and two additional unscaled angular derivatives, including derivatives on the coefficients. More precisely only scaled derivatives through \(D\) of those additional angular derivatives are needed. To verify these bounds, (P8) after the two indicated divisions still gives \(\delta^{J+1}\). Taylor-expand the other smooth coefficients through order \(J\) in the quantities of positive degree. These quantities have scaled \(C^{D-1,\beta}\) bounds \(C\delta(1+R+R^{-1})^{5D}\) or smaller. The highest derivatives needed after the outer divergence are through \(D\) of the shifts and trial field. Integral Taylor remainders are bounded by the product of \(J+1\) such factors times a bounded smooth composition in this scaled norm. Smoothness of the base and the denominator bound justify these operations. Expanding finite products and dropping higher total degrees costs at most the same power of \(\delta\) with additional polynomial factors in \(R+R^{-1}\). For example each monomial in the order-\(J\) coefficient Taylor expansion has at most \(J\) substituted factors in addition to the trial and varied shift factors, each costing at most the displayed \(5D\) in the exponent. Allowing another factor \(D+2\) for the differentiated product and the comparison errors still costs less than \(M/2\). One must not replace an unscaled angular derivative in a discarded term by a pure \(\delta^{-1}\) loss on an unknown. We apply these bounds only to the smooth angular-coefficient templates specified below, with the two ordinary derivatives available as stated. This proves (P10) and the operator estimate, also after differentiation with respect to the inputs.

## 4. Finite recurrence and strong error

Solve the following recurrence with the zero-bottom static inverse of §2, grouping the finite angular coefficients before each inversion:
\[
       \Delta_x w_j=F_{j,\delta}
                      -\sum_{\ell=1}^j P_{\ell,\delta}w_{j-\ell},
                       \qquad 0\le j\le J.                        \tag{P11}
\]
A term of \(w_j\) is an angular coefficient times a fixed half-plane profile linear in \(f\) or \(g\). To see that the profile restrictions are independent of the trial inputs, regard each differentiated angular coefficient in the preceding recurrence as a separate scalar. The operations required on profiles are multiplication by one of finitely many polynomials, differentiation at most twice, addition and static inversion. The terms on the right in the first step are supported off zero and infinity. At step \(j\) require decay order
\[
                       B_j=Q+(J-j)(4D+20)
\]
for each inverted profile. Earlier profiles lose at most \(4D+2\) in the decay order on forming a term of the right side, so each source has at least \(B_j+6\) available. Impose (P6) on each of these sources at that step. This is a finite list independent of the actual angular coefficients. It works for both exponents and also for \(H=0,\mathcal V=V\). Add the conditions \(\int t^h f(t)\,dt=\int t^h g(t)\,dt=0\) for \(0\le h\le4D\). In particular these conditions include the vanishing mean needed for a logarithmic primitive later.

By the angular degree bookkeeping after (P9), any jet of (P7) in an angular coefficient of \(w_j\) uses at most \(j+2\) combined orders. This is true inductively since \(P_{\ell,\delta}\) uses at most \(\ell\) angular derivatives on a preceding term. Thus these coefficients have the two spare ordinary angular derivatives and all required scaled ones by \(J+6<p\). They are smooth at each fixed \(\delta\). The scaled derivatives through \(D\), including two extra ordinary angular derivatives, of the terms of \(w_j\) are bounded by \(C(1+R+R^{-1})^{-Q+2D}\) on the indicated balls, using the annulus derivative bounds of §2 and one extra derivative for the scaled Hölder norm. Constants may depend on the finite block, profiles and reference controls.

Let \(\chi_\delta(R)\) be supported on \([\delta^\eta,\delta^{-\eta}]\), equal to one on \([2\delta^\eta,\delta^{-\eta}/2]\), with \(j\)-th derivatives bounded by \(C_j R^{-j}\) on its transitions. Define
\[
      Z_1(X,\theta)
            =\delta^{a+1}\chi_\delta(d_*/\delta)
                   \sum_{j=0}^J \delta^j w_j(X/\delta,\theta).     \tag{P12}
\]
The support lies in the working chart for small \(\delta\). The new source is in the region where the cutoff is one. Equation (P5) follows from the profile estimates, also after one or any fixed number of parameter derivatives. Each fixed-\(\delta\) profile in (P12) multiplied by the cutoff is smooth up to the bottom and identically zero in a full neighborhood of the seam, so there is no regularity assertion at \(x=0\) needed from a static inverse.

In the region where the cutoff is one, cancellation through \(J\) by (P11) and (P10) bounds the scaled equation residual, including the \(\delta^2\) on the strong equation, by
\[
      C\delta^{a+J+2}(1+R+R^{-1})^M\le C'\delta^{r+22-\eta M}.
\]
Here the products \(P_{\ell,\delta}w_j\) at \(\ell+j>J\) need only two unscaled angular derivatives of the latter term and so satisfy the same estimate. The transitions contribute no more by (P5) with its stronger pre-cutoff exponent \(Q-2D\) and \(\eta Q=100D\). The global ordinary \(C^{D-2,\beta}\) error costs at most an additional \(C\delta^{-D-\beta-\eta}\). Indeed two powers remove the equation factor, \(D-2\) derivatives undo the spatial scaling, and the Hölder norm uses a minimum ball radius comparable to \(\delta^{1+\eta}\), with the sup bound for pairs farther apart. The exponent remaining is
\[
           r+22-\eta M-D-\beta-\eta>0 .
\]
This proves (P3), and the same proof proves its asserted parameter estimates.

For (P4), first take \(H=0,\mathcal V=V\) in the entire construction, without any flat changes, and denote (P12) then by \(Z_1^0\). In this case the exact outgoing solution with the indicated source is \(\mathscr L H_1\). The difference from \(Z_1^0\) has physical source sup norm \(O(\delta^{r+20-\eta M})\), as seen before differentiating the residual, supported in the working chart. The fixed inverse gives the same bound in \(H^1\) on a truncated exterior and then in \(C^0\) on the working tube by local \(H^2\) estimates in three dimensions. On neighborhoods of the pulse support of radii comparable to \(\delta\), the scaled estimates through order \(D-2\) on the source and the scaled Dirichlet estimates therefore give
\[
        \|\mathscr L H_1-Z_1^0\|_{C^{D,\beta}_{\rm sc}}
                             \le C\delta^{r+20-\eta M}.
\]
On that support \(Z_1-Z_1^0=O(\delta^{a+23})\) in the same scaled norm: the first possible order in (P9) involving the old direct shift is 22, and the trial variation divided by \(\delta^2\) also starts at order 22 by (P1). Flat base changes do not occur in the template jets. This gives (P4) and concludes the first correction.

At fixed \(\delta\) the dependence on the old trial in (P12) uses only its transverse jets through \(J+2\) in (P7), and is linear. A further trial increment with zero such jets does not affect \(Z_1\). In particular the derivative of this addition in a regular field variable is square-zero. It is bounded on each of the finite scales needed when \(\delta\) is fixed, by the angular smoothing and the annular cutoff. This last observation concerns change of trial coordinates only, and says nothing about the size of the ordinary \(C^{D,\beta}\) norm of \(Z_1\) as \(\delta\to0\).
