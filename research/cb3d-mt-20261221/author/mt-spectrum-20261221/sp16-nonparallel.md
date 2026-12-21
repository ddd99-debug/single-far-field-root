# A nonparallel second quadrature in the weighted physical return

## 1. The modified target and the two norms

Use **bridge-seam**, **bridge-root**, **bridge-field** and (OS1)–(OS17) of **cost18-symbol**. Work at model frequency one. Keep the comparison (PC11), real homogeneous input box, enlarged low tests through \(M\), real response \(J^0B\), and actual two-domain coupled inverse. The present version uses \(F=\Re U,\ G=\Im U\) with no rotation of the observation. Fix \(N\ge3\) for the number of pressure derivatives after the value, increasing a smaller requested order if necessary. Use
\[
        k=N,\quad K=N+1,\quad m=N+5,\quad q\ge4N+40,\quad
        d_N=\lfloor N/2\rfloor+1 .
\]
Use angular coefficients as in (BR3) with \(N_n=1+|n|\). At the input use the corrected columns (OS15) including the factor \(|n|^{-1-(d_N-r)/3}\) relative to (OS3), \(1\le r\le d_N\), and the exact annihilation of the transverse \(M\)-jet. The row numbered \((e,l)\) uses the full normal derivative and angular multiplier exponent
\[
           a_l=(2l+2+d_N)/3\le d_N,\qquad 2l+e\le N,\quad e=0,1 .
                                                                    \tag{NB1}
\]
Here \(l\) denotes the row index called \(q\) in (OS15). Take \(M>10(q+N+10)\), increasing it further to cover the fixed symbolic depth used below.

Take a fixed nonzero small \(\epsilon\) in (OS1), and fix the full formal second-phase pressure through order \(N\) on the reference sheet with \(p(\theta)=\epsilon\cos\theta\). As shown in **pencil-bypass** and **cost18-symbol** §1, this uses only finitely many of the fixed real graph jets and has angular modes \(1,-1\) only. Choose a real analytic local homogeneous solution \(Y_*\) in conjugated units with zero reference bottom and that pressure jet, using analytic Cauchy data as in (OS2). Use its actual analytic pressure extension in the local calculation. One can use the polynomial in the prescribed pressure coordinates through degree \(N\), then transform to the chosen transverse coordinate. Its size in the finite orders can be taken proportional to \(|\epsilon|\). Work in a smaller fixed chart if needed and choose \(\tau\) afterwards. Use \(Y_*\) on the entire working rectangle by taking that rectangle sufficiently small. The prescribed nonzero \(\epsilon\) is fixed before linearization. At \(\epsilon=0\) the principal nonparallel block would vanish.

In the shifted chart use the trial for the second equation in the form
\[
                          Y_*+V ,                                 \tag{NB2}
\]
where \(V\) has zero bottom and transverse jets through degree \(K\) zero along the whole circle. The trial has the prescribed jets even away from a solution. For definiteness conjugate by \(\sqrt\rho\) before pullback, using the same change on both trial and test functions and a smooth positive extension equal to one outside the collar. This leaves the physical boundary and exterior equations equivalent. If working directly with physical values instead, divide the reference and trial by the unshifted \(\sqrt\rho\) and use physical shape derivatives below. The factor change for a shifted \(a\) gives a local material term proportional to the displacement, zero on the required seam jets. In either convention the Eulerian Dirichlet data after conjugation are those of (OS6).

In (BR10) denote the norms as written by \(\mathcal L^+,\mathcal Y^+\). Use \(\mathcal L^w,\mathcal Y^w\) for the same norms with the single factor \(D_n^{-K}\) omitted, retaining all \(K\) scaled derivatives and the scaled Hölder seminorm of exponent \(1/2\). Keep the same bottom condition and the homogeneous unshifted equation on jets through order \(K-2\) in the field spaces. Write \(\mathcal Y^w_0\) for the kernel of the jets through \(K\). The variable \(V\) in (NB2) belongs to \(\mathcal Y^w_0\). In particular \(V\) has transverse derivatives through order \(N+2\) in the indicated scaled norms. The weak norm allows the field response to the first shape term on the nonzero center.

The inverse estimate of **bridge-field** §2 holds in the weak norms by using (BR13) with all distance powers set to one. The decay \(.955>.92\cdot1.005\) and scaled boundary estimates are unchanged. It also holds with \(q\) replaced by any larger fixed exponent in the data and output norms if the given form coefficients have that regularity. The difference between the actual inverse and its localized Dirichlet particular solution is bounded in every fixed stronger angular order on a smaller chart by the larger local \(H^1\) bound, with an exponential margin, by the homogeneous estimate there. The assumptions concerning the supported-data inverse and the three other faces of the chart are exactly as in (BR13).

The weak jet quotient is
\[
   \Gamma_j Y=\partial_u^j\partial_{A_0}Y|_0,\qquad
          \sum_n e^{\tau|n|} N_n^{q-1-j}|(\Gamma_jY)_n|<\infty,
                           \qquad 0\le j\le N .                   \tag{NB3}
\]
A bounded right inverse \(\mathcal J\) results from the scaled Taylor construction of (BR14) without the factor \(D_n^{-K}\). For each mode the zero bottom, these derivatives, and the homogeneous jet recursion determine the Taylor polynomial through \(K\), which is multiplied by a smooth cutoff equal to one near zero supported in \(d_*\le c/N_n\). Its normalized coefficient in the field is \(N_n^{-j-1}\) times the prescribed row. This yields (NB3). The same statement holds using
\[
                  \Gamma_j^{\,i}Y
                      =(\partial_U^j\partial_A Y)(0,0,\theta)
\]
in (OS5), with the superscript indicating isothermal coordinates and \(Y\) conjugated. The change uses the analytic reference chart from (AR4) and zero trace. On the bottom \(\partial_A\) acts as a nonzero scalar multiple of \(\partial_{A_0}\) and the tangential parameter change has nonzero derivative. The resulting triangular change and its inverse are bounded on (NB3). The actual graph shift is flat to more than the needed order. Use either version to define the bounded projection \(\Pi=I-\mathcal J\Gamma\) onto \(\mathcal Y^w_0\).

The residual will use \(\Pi\) for the field part and stronger rows for its complement. There is no claim that (OS15) is bounded on the whole weak quotient. The next sections prove exactly the bound on the actual residual, including its derivatives.

## 2. Two flat factors recover the full distance weight

Write \(d=d_*=(u^2+A_0^2)^{1/2}\), \(s=(\tau-.92d/b)_+\), \(\delta_n=N_n^{-1}\), \(D_n=d+\delta_n\). For a scalar \(g\in\mathcal L^w\) write \(g_n^\#\) for the supremum over \(Y\) of \(e^{s(Y)|n|}|g_n|_{n,Y}\) with the scaled local norm of (BR10). Thus \(\sum N_n^{q-1}g_n^\#=\|g\|_{\mathcal L^w}\). If \(g_n\) vanishes through degree \(K-1\) at the seam, then for \(P\ge N_n\), in a ball of radius \(c/P\) centered at \(Y\), its \(C^{K,1/2}\) norm scaled by \(1/P\) is at most
\[
      C e^{-s(Y)|n|} g_n^\#
                  \min(1,N_n^K(d(Y)+P^{-1})^K).                 \tag{NB4}
\]
For \(d(Y)+P^{-1}\ge(2N_n)^{-1}\) this is immediate by restricting the original norm. Otherwise Taylor integration along the segment to zero bounds derivatives of order \(j\le K\) by
\(C e^{-s(Y)|n|}g_n^\# N_n^K(d(Y)+P^{-1})^{K-j}\).
Indeed \(s\) increases on that segment toward zero, with only a bounded exponential cost across the stated ball. For the top Hölder part use the original seminorm, which costs \((N_n/P)^{K+1/2}\) at the new scale. This proves (NB4), including for intersected half balls.

A product of \(l\ge2\) factors in \(\mathcal L^w\), at least two of which have the indicated flatness, satisfies
\[
    \left\|\prod_{i=1}^l g_i\right\|_{\mathcal L^+}
                            \le C^l\prod_i\|g_i\|_{\mathcal L^w}.
                                                                    \tag{NB5}
\]
For a frequency tuple put \(n=\sum_i n_i\), \(P=\max_i N_{n_i}\), and take the Taylor gain (NB4) on one flat factor **distinct** from an index attaining \(P\). Use a ball of radius \(c/P\). The product rule and the unweighted scaled estimates on the remaining factors give the distance power \((d+P^{-1})^K\) at cost \(N_{n_i}^K\) on that distinct index. The angular exponential is sufficient since \(\sum |n_i|\ge |n|\). To convert to the output ball of radius \(c/N_n\), cover by smaller balls when needed and use suprema for differences longer than the small scale. This costs \(C(1+P/N_n)^{K+1}\) in the derivative and Hölder factors, independently of the number of balls. At small-ball centers in this output ball the output exponential changes only by a constant and \(d+P^{-1}\le C l D_n\), since \(N_n\le l P\). Consequently
\[
        N_n^{q-1}(1+P/N_n)^{K+1}\le C^l P^{q-1}
\]
as \(q-1>K+1\). This leaves the distinct index able to pay \(N_{n_i}^K\). Absolute convolution proves (NB5). One factor already in \(\mathcal L^+\) can be multiplied by a weak factor of no flatness here **when the latter is fixed smooth with finite angular support**. This last case follows immediately by comparability for bounded shifts. We do not need a general strong-by-weak product rule with no flatness.

In the form source \(K_h\) of (BR11), the difference coefficient vanishes at zero shift and is an analytic function of the extended displacement and its first derivatives with fixed chart factors. The shift uses the physical \(a\) coordinate and the fixed \(A_0\) cutoff of **bridge-root**. Each of the basic shift factors is in \(\mathcal L^w\) and vanishes through degree \(K-1\) by (BR8)–(BR9), \(m=N+5\), and the outer support rule. Each component \(N_n V_n,\partial_u V_n,\partial_{A_0}V_n\) also has this flatness by (NB2). The same applies to angular differentiation of \(V\), using \(|n|\le N_n\). Thus
\[
              K_h V,\qquad (K_h-K'_0[h])Y_*
                              \quad\text{have form data in }\mathcal L^+.
                                                                    \tag{NB6}
\]
For the second expression two shift factors occur in every monomial. \(Y_*\) has fixed smooth coefficients and two angular modes. The smooth axisymmetric chart factors with \(O(C^l)\) fixed-order bounds at degree \(l\) do not change (NB5). The series converge on small balls in (BR8) and the outer norm, by (NB5) and the analytic coefficient expansion, yielding smooth maps. All Fréchet derivatives obtained by replacing variable factors preserve the needed flatness. This is where fixing the jets of the **trial** in (NB2) is essential.

## 3. The root has only one unsmoothed shift contribution

In physical \((u,a)\) put
\[
        H_J=-\zeta(u)\,\frac{J(u,h_0(u),\theta)}
                                       {T_a(u,h_0(u))},           \tag{NB7}
\]
with the joining cutoff of **bridge-root**. This is linear in the coefficients (BR3). Extend it by the same fixed \(A_0\) cutoff as the graph. Its weak shift norms are bounded by (BR8)–(BR9). We claim that
\[
          h-H_J,\quad \nabla(h-H_J)
                    \quad\text{belong smoothly to }\mathcal L^+,
                                                                    \tag{NB8}
\]
where the three derivatives include the angular derivative. Smoothness refers to the trial parameters. At positive distance from the seam the distance factor is harmless, but control across the analytic-weight transition is included.

Use the series \(h_{\rm in}=\sum_{l\ge0} A_l h_{\rm in}^l\) of **bridge-root**. The contribution to \(A_0\) from \(J\) is exactly (NB7) without \(\zeta\). The other contribution to \(A_0\) is \(-(B+J^0B)/T_a\) on the bottom. It has the strict angular margin of (BR5)–(BR6) on the full inner interval as detailed at the end of **bridge-seam**. Near zero use its vanishing through the enlarged \(M\)-jet before division to bound derivatives of order \(j\le K+2\) after division by \(C e^{-(\tau+\gamma)|n|}|u|^{M-j}\|B\|\) for some \(\gamma>0\), on a sufficiently small interval. This follows by Taylor on the fixed true bottom with the complex bounds there, or the parabolic Taylor argument of (BR9). This part has (NB8).

For \(l\ge1\) the inverse powers in (BR9) need to be paid **before** applying (NB5). Set \(H=h_{\rm in}\), \(C_l=u^{2l}A_l\), and \(s_0(u)=s(u,0)\). Let \(H_n^\#\) denote the supremum in (BR8) without \(N_n^q\). By (BR9), Taylor for \(H\), and the product rule, for \(0\le j\le K+2\) one has
\[
\begin{array}{ll}
 e^{s_0 |n|}|\partial_u^j H_n|
        \le C H_n^\# N_n^j\,\min(1,(N_n |u|)^{m-j}),\\
 e^{s_0 |n|}|\partial_u^j (C_l)_n|
        \le C^{l+1} a_n N_n^j\,\min(1,(N_n |u|)^{m+4-j}),\\
 e^{s_0 |n|}|\partial_u^j (H/u^2)_n|
        \le C H_n^\# N_n^{j+2}\,\min(1,(N_n |u|)^{m-2-j}),\\
 e^{s_0 |n|}|\partial_u^j (C_l/u^2)_n|
        \le C^{l+1} a_n N_n^{j+2}\,\min(1,(N_n |u|)^{m+2-j}).
\end{array}                                                        \tag{NB9}
\]
Here \(\sum N_n^q(a_n+H_n^\#)\) is bounded by a constant times the small input size. In the second line derivatives on \(u^{2l}\) cost fixed powers of \(l\) and \(|u|^{-1}\). Splitting at \(N_n|u|=1\) gives the stated powers including the divided cases. Extensions at zero in the third line use the \(m\)-jet vanishing and Taylor division, also at \(j=m-2\).

For each frequency tuple in \(A_l H^l\), take the following factorization according to a largest \(N_n=P\). If this index belongs to \(C_l\), use \(C_l(H/u^2)^l\). If it belongs to \(H\), put that factor in the undivided slot of
\[
                  (C_l/u^2)\, H\, (H/u^2)^{l-1}.
\]
All these expressions agree off zero and extend by the preceding estimates. The largest index thus pays no \(N_n^2\) from division. Each other index costs at most its own \(N_n^2\). Take the distance gain \(N_{n_i}^K(d+1/P)^K\) on any one of the other indices, as in (NB4). To see this also for the differentiated product, use (NB9) directly on a ball of radius \(c/P\): for derivatives of order \(j\le K\) the exponent there is at least \(K-j\), and the factor \((N_{n_i}/P)^j\) recovers the other \(j\) powers. For \(j=K+1,K+2\) this scale factor alone gives the \(K\) powers. These two additional derivatives suffice for the top Hölder norm of the first derivative of the product, by the mean value inequality. An angular derivative is bounded by \((l+1)P\) times the undifferentiated coefficient. One derivative thus costs at most a factor \(C(l+1)P\), paid by the largest index with weight \(P^q\) in place of \(P^{q-1}\). The output conversion in (NB5) applies unchanged. Since \(q>K+2\), the distinct index pays the two division powers and the \(K\) gain. The other divided factors are also covered by their own weights. This gives (NB8) for the series after summation with at most exponential constants in \(l+1\).

The argument gives bounded multilinear maps for these fixed factorizations on Fourier tuples, including separate inputs in every \(H\) slot. The small-ball series and its derivatives converge absolutely, using the smooth dependence of \(H\) into (BR8). Thus (NB8) holds with Fréchet derivatives in the same norms. Multiplication by the cutoffs preserves the estimates. For extension in \(A_0\) use \(s(u,A_0)\le s_0(u)\), \(D_n(u,A_0)\ge D_n(u,0)\). The independent outer variable enters only at \(|u|\ge1.095b\tau\), where \(s=0\) and \(D_n^{-K}\) is bounded. Its \(C^{q+m+12,1/2}\) norm pays the Fourier sum and fixed derivatives by integration by parts. On any separated closed annulus in the inner interval, (BR6) with the angular margin of **bridge-seam** and the unweighted margin \(.81\cdot1.12<1\) on the free profiles give bounded unweighted norms of every fixed order of the inner root. The outer trial needs only its stated finite norm. This distinguishes the estimates required for the solution map from any extra smoothness obtained after returning the actual root.

Combining (NB6) and (NB8), the full physical source on the second component has the decomposition
\[
             K_h(Y_*+V)
                    =K'_0[H_J]Y_*+\mathcal R,\qquad
                           \mathcal R\in\mathcal L^+ .             \tag{NB10}
\]
This is a statement about all fluxes and scalar terms of the form, before taking divergence. The change-of-variable difference source vanishes in jets through the required order \(K-2\) after taking divergence because the shift is flat far beyond \(K\). For (NB10) and its derivatives the terms on the right have the same property. The leading term is evaluated at the fixed reference and is linear in the free columns. This is an exact decomposition at each trial state.

## 4. The nonlinear field residual and its principal block

Use (BR15) with \(V\in\mathcal Y_0^w\) and actual trial (NB2) on the right. Compute \(B',h_{\rm out}'\) as before and let \(Y'\) be the **returned** second component in local pulled coordinates. Set
\[
          V-\Pi(Y'-Y_*)=0,\qquad
                       \Theta(Y'-Y_*)=0 .                        \tag{NB11}
\]
Here \(\Theta\) takes the isothermal pressure rows (OS15), with output frequency \(n\), scale \(1/|n|\), exponents (NB1) and output space \(\ell^1(e^{\tau |n|}N_n^q)^{N+1}\). At finitely many low frequencies take any nonsingular triangular row convention, for instance scale one at zero. The second equation is equivalent mode by mode to \(\Gamma(Y'-Y_*)=0\) since the row combinations are triangular with nonzero diagonal. Thus (NB11) is equivalent to equality of the full second field and the prescribed trial. Keep \(B-B'=h_{\rm out}-h_{\rm out}'=0\) and the same finite spectral and endpoint equations.

To prove the Banach assertion for (NB11), denote the unshifted response of the second component to form sources in that component by \(\mathcal R_0\). It is the restriction of the **coupled** inverse. The exact splitting is
\[
   Y'-Y_*
     = Y_{\rm hom}+\mathcal R_0 K'_0[H_J]Y_*
                        +\mathcal R_0\mathcal R .                 \tag{NB12}
\]
Here \(Y_{\rm hom}\) is the homogeneous background minus \(Y_*\), including the response to the real trace and the other exterior data. It has zero trace on the larger analytic bottom and is controlled in every fixed angular order with a strict margin at the seam by **bridge-field** §2. This includes parameter derivatives with fixed local equation and bottom. The last term is in \(\mathcal Y^+\) by (NB10) and (BR13). The middle term is in \(\mathcal Y^w\) by weak multiplication and the weak inverse. All three terms have the required homogeneous jets to order \(K-2\) in their equations and zero bottom. Thus the projection in (NB11) is well defined. The actual first two quadratures are coupled at the exterior sphere throughout, including any mode mixing in \(Y_{\rm hom}\) and the global part of the inverse.

For any \(Z\in\mathcal Y^+\), the \(j\)-th isothermal jet has the weights \(e^{\tau |n|}N_n^{q+N-j}\) by (BR14) and the fixed analytic change. The normalized work of \(\Theta\) before its angular output norm is at most a sum of \(C N_n^{a_l-j}\) times these jet values. Hence
\[
   \|\Theta Z\|_{\ell^1(e^{\tau |n|}N_n^{q+N-d_N})}\le C\|Z\|_{\mathcal Y^+}.
                                                                    \tag{NB13}
\]
Here \(N-d_N\ge1\) for \(N\ge3\). Thus the remainder in (NB12) has compact image in the pressure output norm on bounded small balls. Its Fréchet derivatives are compact as linear maps there. This follows from the finite angular dimensions and the uniform vanishing of the tails after inclusion of the stronger sequence norm. The homogeneous term satisfies the same conclusion by its strict angular margin. In particular compactness is proved after the row multipliers even for interactions whose input and output frequencies differ without bound.

It remains to identify the fixed leading term in (NB12). In the smaller chart the extension in (NB7) has no normal cutoff and \(\zeta=1\). Subtracting \(H_J\partial_a Y_*\) there from the local material response to \(K'_0[H_J]Y_*\) gives a solution of the unshifted homogeneous equation. This follows by differentiating the pulled equation on the unchanged local solution, including the change of density in the form. On the bottom its value is
\[
             -H_J\partial_a Y_*
                     =\frac{\partial_a Y_*}{T_a}J .              \tag{NB14}
\]
The ratio is the same in isothermal coordinates by zero trace. Thus it is exactly the analytic \(r\) of (OS2) with the two prescribed sidebands. The subtracted material term has zero jets through all tested degrees by the enlarged real moment choice. Use the actual-source proof of **cost18-symbol** §8 with depth \(J_0=4N+20\) (or larger), and the finite symbol construction through that depth. It computes (NB14) including the shift of the output angular number, the branch amplitude, all low analytic terms of the pressure ratio, and the zero-bottom remainder. The solution with the real trace alone differs only by a homogeneous second component and does not enter this principal calculation. For fixed local data, changing the far geometry or the coupled inverse contributes a homogeneous difference in the larger second chart with bounded local \(H^1\) norm. Thus after \(\Theta\) this change is compact, also in first parameter derivatives by the same local bounds.

It follows that the derivative of the actual pressure part with respect to the free coefficients has, **at every trial state**, the operator (OS16) modulo compact operators. In particular, after conjugation by the output and input sequence weights, the positive high frequencies have the blocks
\[
           \epsilon\,\mathcal M
                         (e^\tau S-e^{-\tau}S^*)                 \tag{NB15}
\]
modulo compact terms, using the two invertible blocks of (OS16) and (OS17). Here \(S\) is the unilateral increasing shift on a high-frequency half-line and \(S^*\) is the decreasing shift, in the sequence sense. The shift factor equals
\((e^\tau I-e^{-\tau}(S^*)^2)S\), whose first factor is invertible by the norm-convergent Neumann series. The opposite frequencies are conjugate paired. Bounded low frequencies affect only finite-dimensional terms. This proves Fredholmness of the pressure block. The other parameter derivatives of that pressure part are compact by (NB12)–(NB13) and the homogeneous difference argument. In particular the calculation never divides by \(p(\theta)\) or \(p'(\theta)\) at their zeros.

For the full derivative the \(B,h_{\rm out}\) output corrections are compact by the larger-box and smooth real-side estimates of (BR4) and **bridge-root**. The \(V\) derivative of the first residual in (NB11) is \(I-\Pi\mathcal R_0 K_h\) on \(\mathcal Y_0^w\), invertible on sufficiently small balls by weak multiplication and (BR13). The block from \(c\) to this residual is only required to be bounded. After the identity blocks and the compact terms are accounted for, triangular elimination thus proves Fredholmness of the full derivative, with the additional spectrum and observation coordinates of finite dimension. This conclusion uses a fixed small neighborhood of the auxiliary center, or of regular zeros obtained from it with the same inverse bounds.

## 5. Rank completion and what is returned

We give the details of the changes required in **bridge-return** §3. At the auxiliary center take \(B=h_{\rm out}=c=V=0\), with second background \(Y_*\) on the chart and the same zero backgrounds near the endpoint balls and three spectral controls as in that section. Keep the real center \(T\). These choices give a zero of the local-background equations. The \(V\) column gives the identity in the first part of (NB11) and zero elsewhere at this center, since \(K_0=0\). Hence a continuous functional annihilating the range of all columns has zero component on \(\mathcal Y_0^w\).

The weighted pressure output in (NB11) still admits approximation of every finite list of trigonometric polynomials independently of the endpoint readings and with real increment tending to zero in its working chart. Invert (OS15) on those finitely many output modes to ordinary isothermal pressure jets. Prescribe an analytic pressure polynomial in the tangential parameter for each mode with these jets, zero bottom value and the homogeneous equation. The fixed-neighborhood construction in **bridge-return** §3 applies to these data. Namely the mode system in the normal variable for \((N_n w,\partial_u w,\partial_{A_0}w)\) has analytic first-order tangential coefficients uniformly bounded, and zeroth order coefficients \(O(N_n)\). At iteration \(l\) the Cauchy estimate with \(l\) equal tangential radius losses gives the bound \([C|A_0|(l+N_n)]^l/l!\) times the initial analytic norm. This converges for a fixed normal width independent of the mode, although its norm may depend on the finite list. The analytic coordinate conversion and normal factors can be included on a reduced common width. The mixed approximation of **ring-density** on the larger charts gives convergence in \(\Theta\) by the strictly stronger homogeneous angular margin, since these approximation differences have no local form source when \(B,h_{\rm out},c,V\) are fixed. The real and simple-root increments converge in the same spaces as for (BR16). Thus the pressure and endpoint functionals vanish, by density of the finite Fourier sums in the weighted \(\ell^1\) output and independence on the endpoint balls. The separated three geometric controls eliminate the full spectral-matrix functional.

For the remaining two real components of an annihilator, varying \(h_{\rm out}\) gives the identity plus the effect on the real field from the second-component form source. This latter field is homogeneous with zero bottom trace on the full real working strip and can be approximated there by the real cap columns, killing its pairing. Thus the outer functional vanishes. For \(B\), the changed real trace also enters, but the incremental real field minus \(J^0\dot B\) in conjugated units has zero lower trace and is homogeneous on the larger box where \(\chi_0=1\). Only the box functional remains and the same approximation on that box converges in \(\mathcal B\). This leaves the identity in \(B\), so the annihilator is zero. By the already proved Fredholm property finitely many real plane columns complete the rank. Finite kernel normalizations can now be added at this center. These planes are auxiliary columns only.

The physical realization and uniformity argument of **bridge-return** §§3–4 can be used with the following specific changes.

* Use \(Y_*\) for the second local center and fix \(\epsilon\ne0\) throughout the rank and finite-cover argument. The two real coordinates on the actual exterior remain the original \(F+iG\). There is no final rotation from a parallel center.
* Require convergence of the projected field in \(\mathcal Y^w_0\) and the other part in the sequence norm of (NB11). For errors in the homogeneous backgrounds this follows directly from the angular margin on larger patches. The supported form sources at identical inputs are the same. Their response differences are homogeneous on the two respective local charts with the same zero traces. Therefore the actual local \(H^1\) convergence of the inverses in (RG22) upgrades to both required norms with first parameter derivatives. The nonzero \(Y_*\) in the source makes no difference because \(K_h(Y_*+V)\) has bounded supported form norm with its first derivatives in the trial ball, by (NB10) and the weak estimates. The separated spectral, observation, and exposed-wall tests use the same finite unweighted norms.
* For a varying real response operator \(J^0\) use the convergence in (BR9) proved in **bridge-return** §4. For the contribution to \(A_0\) after subtraction of the free mode use the extra \(D_n^{-K}\) weight as in (NB8). Angular tails are still exponentially small uniformly by (BR5)–(BR6), and near zero the fixed extra vanishing power beyond \(K\) makes the restricted norm small uniformly for each of the finitely many remaining modes. Away from zero fixed derivative convergence suffices. For the other powers, (NB9) and the multilinear bounds after it use only the data in (BR9) and the root in (BR8), so the same finite truncation in degree and frequency for the varying \(A_l\) proves convergence of (NB10) including the first derivatives of its **strong** remainder. The fixed \(H_J\) term is unchanged. This verifies continuity in the stronger pressure residual used for regular zeros. The rest of the compact-cover argument and the genuine one-plane realization have the same inputs as for (BR16).

At a zero, (NB11) restores the exact second equation on the shifted material. The true real root and all its sharp budget estimates are the same as in (BR7), since only the even analytic \(J\) is added to the real source construction. Undo the pullback and restrict the real component to the physical exterior as in **bridge-return** §1. The complete real mirror jet is retained and the actual imaginary pressure agrees with the prescribed formal data through degree \(N\) everywhere on the circle. Noncharacteristic recursion gives the corresponding field jet through degree \(N+1\), since the actual graph agrees with the reference to the higher required orders. The leading pressure functions of the two true phases are proportional to \(1\) and \(\epsilon\cos\theta\) in physical arclength. They are independent as functions on the whole circle. This is a full-circle finite-order statement at each fixed \(N\), with the fixed finite endpoint prefix and the independent physical mismatch of the original realization. No uniform apparatus or uniform inverse as \(N\to\infty\) or \(\epsilon\to0\) is supplied.
