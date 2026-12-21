# Inserting actual complex endpoint pairs during the arc construction

This chapter is an optional addition to **arc-design**, **arc-multiplier** and the low system and regular induction for (B3). It uses the old equation **at its solved physical body**, with its regular inverse. It does not add any new illumination or change the sampled rays. The new endpoints form an adaptively sparse table. The result does not prescribe an arbitrary pre-existing infinite table.

## 1. Statement and insertion point

For each step of the arc construction prescribe any finite number of directions of the given schedule, with repetitions allowed, and any lower cutoffs for the corresponding indices. Empty steps are allowed. One can add at that step a pair on each listed direction, with indices beyond the prescribed cutoffs, retaining every previously solved equation. At the final single physical limit the complex mirror-normal derivative is zero at **both** endpoints of every added pair. One may also start with the separately given fixed finite prefix. In particular every direction can occur infinitely often. The added indices can be taken so late that the sum of \(j^{-c}\) over the added table converges for every \(c>0\).

Insert one finite group just **before** raising the previously solved transverse order from \(m-1\) to \(m\), at an arbitrarily large finite \(m\ge L=24\). Use the regular old system already on the scale \(p=m\), with both exponents \(\beta=1/2,1/4\). Numbering of transverse degrees, angular modes and profile widths is as in (B6). At every old zero the real and imaginary components of
\[
                  F+i W=e^{-i\theta}\sqrt{\rho}\,U_A
\]
satisfy symmetry through degrees \(m-1\) and \(m+1\) on the target arc respectively. Here \(U_A\) denotes the physical total on the true material, and \((x,\rho,\theta)\) are **physical** coordinates. Use \(\theta=0\) at the marked point and the frame \(e_t=e_z,\ e_s=e_y\) of the construction. All calculations apply after translating the angular origin and the angular control functions consistently. At actual points of the mirror the two readings
\(\partial_x F,\partial_x W\)
vanish simultaneously if and only if \(\partial_x U_A=0\). The multiplier is independent of \(x\) and nonzero. No choice of phase discards a coordinate.

The old system is used with the following properties of the arc induction.

* Its derivative in the old variables is an isomorphism on the two stated scales, with the fixed finite normalizations and any previously inserted endpoints included. The old field trial in pulled coordinates has the form
\[
             V+(I-\mathcal D\mathcal J)\mathscr L H+v_{\rm reg},
                                                                    \tag{SE1}
\]
where \(\mathcal J\) denotes (B9), \(\mathscr L\) is the unperturbed central linear term of **arc-multiplier** and \(v_{\rm reg}\) has at least ordinary \(C^{p+14,\beta}\) regularity in the working chart. In particular one can evaluate new interior observations on this trial. At a zero it is exactly the physical pullback. The finite observations outside this chart continue to use the full physical response.
* The nonlinear estimates for the regular remainder use the weak \(\mathcal B^{p-2}\) shape bound of (B8), including the fixed higher weighted derivatives in (B7). The linear low terms and older scalar rows use (B13)–(B15). These estimates hold on fixed small old neighborhoods with first derivatives, and after conjugating by small angular translations with any fixed few parameter derivatives needed below. The old regular solution can be lifted to higher integral scales as in the arc induction. No uniform inverse bound in \(m\) is used.

We verify below the additional translation, scale and finite-reading assertions needed to reapply this induction. In particular the new observations are fixed physical points, even if their coordinates in the changing chart vary.

## 2. Actual scales and the added variables

Suppose \(k\ge1\) pairs are to be inserted, on specified directions \(\lambda_{r_i}=\pi/[12(r_i+1)]\), \(1\le i\le k\). Choose distinct numbers \(s_i\in(1,2)\). For a small common \(\delta>0\) write the actual mirror point on direction \(\lambda\) at radial increment \(t=\rho-b=b\sqrt2\,\delta s\) as \(X_{\delta,\lambda}(s)\). Along this ray the distance \(u\) from the marked point solves
\[
    \rho^2=b^2+2b u\cos\lambda+u^2,\qquad
    \theta_{\delta,\lambda}(s)
          =\arctan\frac{u\sin\lambda}{b+u\cos\lambda}.
\]
Thus \(u=b\sqrt2\,\delta s/\cos\lambda+O(\delta^2)\) and the angle is \(O(\delta)\) in every fixed \(C^l([0,3])\) norm. The whole interval of angles used lies in the interior of the chosen arc. The actual points with \(s>0\) sufficiently small in physical scale are in the visible fluid by the uniform transverse geometry.

With \(D\) the original sample shift, select \(j_i=2^{r_i}(2l_i-1)\) for each direction so that at the two exact distances
\[
             u_i^v=(D+(2j_i+v)^{1/3})^{-1},\qquad v=0,1,
\]
the scaled coordinates \(s_i^v=(\rho(u_i^v)-b)/(b\sqrt2\,\delta)\) both tend to \(s_i\) as \(\delta\downarrow0\). This follows by rounding the exact continuous index for \(s_i\) in the indicated progression. For each fixed group, \(j_i\asymp\delta^{-3}\), and the rounding changes the scaled coordinate by \(O(2^{r_i}\delta^3)\). The two numbers \(s_i^v\) are distinct and their distance is comparable to \(\delta^3\). Repeated directions cause no collision since their \(s_i\)'s are distinct. The actual constraints will use values and **divided differences at these exact two coordinates**, without assuming an error is small compared with their difference.

Take real \(g\in C^\infty_c((5,6))\) with
\[
                   \int z^a g(z)\,dz=0\quad (0\le a\le3).
\]
Use the profile \(\varphi(z)=g(z)/z\), extended by zero. For either \(f=1\) or \(f=\sin\theta\) take
\[
              H_{\delta,g,f}
                =\frac{U}{P(U)}\,\delta^{m-1}
                      \varphi(U/\delta)\gamma(A/\delta) f(\theta).
                                                                    \tag{SE2}
\]
The sum of finitely many such inputs with real coefficients \(c\) is included *before* the fixed smoothing (AR21) and any fixed (AR24). This is exactly (B6), since \(\langle n\rangle_*=1\) on these angular modes. Each input has zero wall jets to every order at the seam. The support avoids the rescaled observation region, which lies at \(U/\delta=s+O(\delta)\) for \(0\le s\le3\). The smoothing need not preserve this separation, and we do not require it to.

## 3. Re-solving all old equations before measuring

On any given bounded coefficient ball in \(c\), the old equation with the new input converges, in \(C^1\) on a small old neighborhood, to the old equation independent of \(c\). The added weak shape norm is \(O(\delta^{1-\beta})\) by (B8), the normalized low and the old scalar linear terms are small by (B13)–(B15), and the nonlinear estimates use this weak norm. The same assertions hold for fixed angular derivatives of the added profiles, because they have only the three angular frequencies \(0,1,-1\). For any **old** fixed fluid point the new linear term and its required derivatives are small by the separated-kernel estimate or (B10) on a neighborhood of that point. On these neighborhoods the new unsmoothed displacement is zero for all sufficiently small \(\delta\). The smoothing difference is small through every fixed needed order by (AR22) applied with the weak bounds. The finite old measurements on (SE1) at fixed spatial positions can thus include the coordinate changes caused by all earlier displacements. The full isolated spectral projection is affected only by a small \(C^1\) change of both defining embeddings and their parameter derivatives as before.

The old inverse and contraction consequently give old variables depending on \(c\), with difference from the old center \(o(1)\) in \(C^1\) of \(c\). In particular this holds for the regular field term into \(C^{m+14,\beta}\) on the strong scale. We will use the following more precise shape assertion. The change in the *older* profile coefficients tends to zero also with five extra angular derivatives in the weaker exponent. To see it, apply the same implicit comparison to the conjugated old system with translation parameter \(\sigma\), leaving the new amplitudes as prescribed parameters. On the new terms all rotation derivatives of (SE2) preserve the small bounds, and their central Euler errors satisfy (B10) with any fixed additional derivatives. Under conjugation the old angular multipliers commute with translations. The fixed mean correction \(\chi_*\), the far coefficients, and the flat smoothing differences have smooth translated dependence as in the old equations. For clarity about the moving chart points, each old point has a fixed positive distance from the seam, however small. On its coordinate neighborhood the old profile maps and linear fields have bounded derivatives of every required fixed order by (B7), off-seam evaluation and local regularity. The translated old trial term \(v_{\rm reg}\) evaluated at a moving point has all mixed derivatives through order seven as an evaluation map on the indicated scale, since \(m+14\) exceeds that order. The inverse chart on these neighborhoods has the corresponding parameter derivatives by its fixed Jacobian bound. Thus the old equations converge with five translation derivatives, one \(c\) derivative and the needed old-variable derivatives on a possibly smaller neighborhood. This uses the same product and smooth-inverse bounds as for the first derivative. Each differentiation of the form coefficients gives products of the same types in the weak norms, and linear off-seam evaluation uses only that finite number of additional derivatives. Uniform inverse bounds and implicit differentiation give convergence of the translated old solutions and their first \(c\) derivatives through those five orders. At \(\sigma=0\) these are indeed the angular derivatives by strong-to-weak continuity and uniqueness of the translated solution. No infinite differentiability of point evaluation on a single fixed Hölder space is invoked.

In particular, before adding (SE2), the shape displacement formed with the re-solved *older* coefficients converges in \(C^{m+5,1/4}\) to the original one, including one derivative in \(c\), by (B6)–(B7) at fixed earlier widths and (AR14). Its linear field and low lift converge in at least \(C^{m+4,1/4}\) by the corresponding fixed-scale estimates. The lift \(\mathcal D\mathcal J\mathscr L\) of the **new** profiles in (SE1) tends to zero in the latter norm as well. Indeed the low jets tend to zero by (B13) and the raw row estimates in §4 of **arc-multiplier**, with any fixed number of angular derivatives by the finite-mode property and smoothing of the separated error. Use the lifting at the higher regularity. These statements concern only changes in the old coefficients, regular terms and lifting. Ordinary high radial norms of the new Euler solution are not small.

## 4. The two blow-up limits in the true linear field

Use Fourier transform \(\widehat g(v)=\int e^{-ivz}g(z)\,dz\). On \(a\ge0,\ u\in\mathbb R\) put
\[
 \begin{split}
       J(a,u)&=\frac1{2\pi}\int e^{ivu-a|v|}\widehat g(v)\,dv,\\
       T(a,u)&=\frac1{2\pi}\int
                        e^{ivu-a|v|}\widehat g(v)\frac{dv}{|v|}.
 \end{split}                                                        \tag{SE3}
\]
Both are smooth up to the closed side and \(T_a=-J\). Letters \(a,u\) in (SE3) are the **scaled conformal** coordinates \(A/\delta,U/\delta\), not physical coordinates. For the dephased Euler response of (SE2), the limits on compact sets in that closed side are
\[
 \begin{split}
     \delta^{-m}\Re \mathscr E H_{\delta,g,f}
                      (\delta a,\delta u,\theta)&\longrightarrow
                                          -J(a,u) f(\theta),\\
     \delta^{-m-2}\Im \mathscr E H_{\delta,g,f}
                      (\delta a,\delta u,\theta)&\longrightarrow
                                      -a T(a,u) f'(\theta).
 \end{split}                                                        \tag{SE4}
\]
Convergence holds with each prescribed finite number of scaled derivatives, including angular derivatives. The local material correction \(H_{\delta,g,f}V_A\) is zero on the part \(0\le u\le4\) used below.

To verify (SE4) use the volume parametrix (B10), now only at fixed \(n=0,\pm1\). The Euler boundary datum at angular frequency \(n\) in dephased variables is \(-\delta^m g(U/\delta) f_n\). The leading real amplitude before that minus sign is \(e^{-\lambda A}\), where \(\lambda=(\xi^2+n^2)^{1/2}\). For the imaginary coordinate take the shifted difference divided by \(2i\). At fixed \(n\), the first shift-odd term of the volume amplitude, before the datum sign, is
\[
                    -\frac{n}{i\lambda^2}
                         (\lambda A)e^{-\lambda A}.
\]
Indeed in (B10) the constant part of the shifted potential gives \(-2n\epsilon_1/\lambda^2\). For this term the decaying solution correction is \(-n\epsilon_1 y e^{-y}/\lambda^2\), \(y=\lambda A\), since \((\partial_y^2-1)y e^{-y}=-2e^{-y}\). The nonconstant part of \(v\) has a factor \(A\) and \(v(0,U)=1\) for all \(U\). The slow derivative terms, starting at order \(\lambda^{-1}\), have no shift. All other shift-odd terms are thus \(O(\lambda^{-3})\) at fixed \(n\). These bounds hold for the full amplitudes with each fixed number of \(y,U\) derivatives, with bounded polynomial times exponential factors in \(y\). Equivalently each shift-odd insertion has the explicit factor \(n\epsilon_1\lambda^{-2}\), and the remaining nonleading insertions gain at least one inverse power. Multiplication by the negative datum gives the factor \(n/i=-in\) in the second limit.

Set \(v=\delta\xi\). The leading Fourier integrals now give (SE3)–(SE4) by dominated convergence, since the imaginary amplitude after rescaling is bounded by \(C a/|v|\) times \(|\widehat g(v)|\), with polynomial factors for differentiated terms. For the remaining terms one may bound the real error by order \(\lambda^{-1}\) and the imaginary error by order \(\lambda^{-3}\) for \(\lambda\ge1\). Scaled spatial derivatives cost at most fixed powers of \(1+\delta\lambda\). The four zero moments give \(|\widehat g(v)|\le C |v|^4\) near zero, so the latter integrated error even after division by \(\delta^2\) is \(O(\delta)\), using \(\lambda\ge |v|/\delta\). The low frequency omission is harmless by the same bound.

For clarity the global correction in (B10) can here be taken \(O(\delta^{m+5})\) in any preassigned fixed smooth order. For the integrated equation residual choose the parametrix order with four additional powers of decay and use
\(\delta^{m+1}|\widehat g(\delta\xi)|\le C\delta^{m+5}|\xi|^4\)
against the integrable bounds. The low frequency lifting and the outer \(A\)-transition obey the same estimate. On the separated \(U\)-transition, the integrated kernel on the support of the datum is smooth in the source variable through four more derivatives by the off-diagonal integrations by parts in (B10). Subtract its degree-three Taylor polynomial in the source variable before integration. The vanishing moments and the remainder give the same \(\delta^{m+5}\) bound. The fixed inverse on the residual now gives the assertion, including all mixing by the actual exterior. This proves (SE4) for the central linear term used in (SE1), without a symmetry assumption on the rest of the body.

## 5. Removing the old Taylor rows before taking limits

Let \(Q_R(t,\theta)\), \(Q_I(t,\theta)\) be \(\partial_x F,\partial_x W\) read on \(x=0,\ \rho=b+t\) at the old equations re-solved in §3, including the new profiles with parameters \(c\). They are actual physical fields, since the old full field equation has been solved. For a scalar \(h\) let
\[
                [h]_j(s)=h(s)-\sum_{\ell=0}^j
                                      h^{(\ell)}(0)s^\ell/\ell! .
\]
At each **fixed angular argument** inside the arc the old rows give
\[
 \begin{split}
      Q_R(b\sqrt2\,\delta s,\theta)
                      &=[Q_R(b\sqrt2\,\delta\,\cdot,\theta)]_{m-2}(s),\\
      Q_I(b\sqrt2\,\delta s,\theta)
                      &=[Q_I(b\sqrt2\,\delta\,\cdot,\theta)]_m(s).
 \end{split}                                                        \tag{SE5}
\]
Use the identities on the solved old manifold also when differentiating in \(c\). It is essential that they hold identically on a neighborhood in the arc. A flatness assumption only at the marked point would not justify this step.

For \(0\le s\le3\) define the two rescaled readings along each actual ray by multiplying the respective lines in (SE5) by \(\delta^{1-m},\delta^{-m-1}\), and **then** setting \(\theta=\theta_{\delta,\lambda}(s)\). Write \(D_*=\partial_u-\partial_a\) in the coordinates of (SE3), and define
\[
      R_g(s)=\big[D_*(-J)(s,s)\big]_{m-2}(s),\qquad
      I_g(s)=\big[D_*(-aT)(s,s)\big]_{m}(s) .                      \tag{SE6}
\]
The bracket notation in (SE6) applies to the whole function of the single diagonal variable. For a sum of inputs (SE2) indexed by \(i\) with coefficients \(c_i\), the limits of the two readings are
\[
 \begin{split}
    &d_R s^{m-1} + \frac1{b\sqrt2}\sum_i c_i f_i(0) R_{g_i}(s),\\
    &d_I s^{m+1} + \frac1{b\sqrt2}\sum_i c_i f_i'(0) I_{g_i}(s),
 \end{split}                                                        \tag{SE7}
\]
uniformly with one derivative in \(s\), one derivative in \(c\) and their mixed derivatives, on the bounded parameter ball. The constants \(d_R,d_I\) are the old center Taylor coefficients of \(Q_R(t,0),Q_I(t,0)\) at degrees \(m-1,m+1\), respectively, multiplied by \((b\sqrt2)^{m-1},(b\sqrt2)^{m+1}\).

Here is the justification in actual moving coordinates. Split (SE1) into the Euler terms in (SE4) and all remaining terms. The material corrections of the new profiles vanish identically in the indicated comparison subregion. In passing to physical coordinates there the new direct shift is zero, and its smoothing error is small in every fixed needed derivative with one \(c\) derivative by §3. More precisely the chart on this subregion can be represented by omitting the direct new shift while keeping its smooth correction. The resulting smooth-chart coordinates, including the older direct shifts, converge in \(C^{m+4}\) with one \(c\) derivative to the old center. This follows by applying the implicit inverse formula to the chart without the direct new shift. The latter inverse sends the observation set into \(U/\delta\le4\) by the fixed linear jet and a uniform second derivative bound. Thus it is also the inverse of the true chart there. The statement includes a one-sided neighborhood of the seam and one of the positive observation points, so the same identification holds for the needed derivatives.

The regular terms lifted this way converge with a \(c\) derivative in at least \(C^{m+3}\) as fields by §3. Apply Taylor's formula in (SE5) to these terms separately. It removes every possible lower-degree contribution from recalibration, even one without a bound in powers of \(\delta\). The leading regular terms then converge to the two displayed monomials with \(c\) derivative tending to zero. This uses the convergence at fixed \(\theta\), also for an angular derivative, and \(\theta_{\delta,\lambda}=O(\delta)\) in \(C^1\). For example the imaginary normal derivative requires \(m+1\) transverse derivatives and at most one additional angular derivative of that normal derivative, all available in \(C^{m+3}\) of the field.

For the Euler terms the inverse chart at \(x=0,t=b\sqrt2\delta s\) has
\[
     (A/\delta,U/\delta)=(s,s)+O(\delta),\qquad
     \partial_x =\frac{\partial_U-\partial_A}{b\sqrt2}
                       +O(\delta)(\partial_U,\partial_A)
                       +O(\delta^q)\partial_\theta
\]
for every prescribed fixed \(q\) in the last term. These estimates hold with the needed scaled derivatives through order \(m+2\), and the error estimates hold also for a \(c\) derivative. Indeed the direct transverse chart shift is real and leaves the physical angle unchanged. It starts in degree \(L-1\) and all actual smoothing differences are flat to every order. The angular coordinate change and any phase change from dephasing are therefore flat with uniform fixed-order estimates. A change of the positive multiplier has leading factor one and bounded derivatives. Consequently no real component leaks into the imaginary estimate at order \(\delta^{m+1}\). A bounded derivative of the multiplier acting on the *field* itself costs an extra positive power of \(\delta\) compared with the leading normal derivative. Applying (SE4) and the subtractions at the fixed angular argument in (SE5) now gives exactly (SE6)–(SE7). The \(c\) derivative statements follow by the product and chain rules from the same bounds. In particular the leading matrix is independent of \(c\).

## 6. Independent values and first derivatives

The real linear maps on the allowed \(g\)'s
\[
     g\longmapsto (R_g(s_i),R_g'(s_i))_{i=1}^k,\qquad
     g\longmapsto (I_g(s_i),I_g'(s_i))_{i=1}^k                     \tag{SE8}
\]
are separately onto \(\mathbb R^{2k}\). For a proof, the kernels in \(z\) of \(J,T\) are
\[
   \frac{a}{\pi((u-z)^2+a^2)},\qquad
                -\frac1{2\pi}\log((u-z)^2+a^2)
\]
respectively. The first is the elementary half-plane Poisson kernel. For the second, differentiate in \(a\) and use \(T_a=-J\), with both representations tending to zero at infinity because the mean of \(g\) is zero. The separation \(5<z<6\) allows all Taylor differentiations at \(s=0\).

A linear relation in either map makes the corresponding kernel a polynomial of degree at most three on \((5,6)\), because the only restrictions on \(g\) are those four moments. Differentiate in \(z\) once, so every term is rational. The Taylor subtractions at \(s=0\) then have poles only at \(z=0\) if any. At a positive \(s_i\), the two poles before the subtractions are \(z=(1\pm i)s_i\). In the real case \(D_*\) applied to the Poisson kernel gives a genuine pole of order two at each of them, since the directional derivatives of \(u-z\pm i a\) are \(1\mp i\ne0\). The \(s\) derivative raises the order to three because each pole moves with nonzero derivative. In the imaginary case \(D_*(-aT)=T-aD_*T\) gives a logarithmic term and a genuine simple pole, and its \(s\) derivative gives a genuine double pole. After the extra \(z\) differentiation these leading orders are increased by one in each case. The putative rational identity therefore kills first each derivative coefficient and then each value coefficient, since the poles for distinct \(s_i\) are disjoint. This proves (SE8).

Choose \(2k\) profiles dual to the first map with \(f=1\), and \(2k\) dual to the second with \(f=\sin\theta\). Absorb the constant \(b\sqrt2\) into their normalization. Thus the evaluation of (SE7) at the centers and its first derivatives give an affine map with identity linear part on \(\mathbb R^{4k}\).

## 7. Actual pair solution, inverse and passage to the limit

For each rescaled reading \(Z_{\delta,\lambda}\) in §5 impose at the two actual endpoints
\[
       Z_{\delta,\lambda_{r_i}}(s_i^0)=0,\qquad
       \frac{Z_{\delta,\lambda_{r_i}}(s_i^1)
                   -Z_{\delta,\lambda_{r_i}}(s_i^0)}
                 {s_i^1-s_i^0}=0 .                                \tag{SE9}
\]
Convergence in (SE7) and the integral formula for the divided difference imply \(C^1\) convergence in \(c\) of these **exact** equations to the affine map of §6. First fix a bounded ball containing its unique zero with room to spare, then take \(\delta\) small in all preceding estimates. Contraction gives a true regular zero of (SE9) on the re-solved old manifold. No small residual is identified with a zero. At each chosen \(\delta\) the rescalings and the finite differences are invertible real row operations. The Schur complement after the old block is exactly the derivative just proved invertible, so the augmented derivative is an isomorphism on both Hölder scales. The weak and strong solutions coincide by the old contraction and uniqueness. No uniform bound for the new inverse as \(\delta\to0\) is required.

Subsequent equations may use the raw two complex values at the **fixed** points, evaluated on (SE1) at their true inverse images. No differentiated Taylor subtraction is needed then. At the selected positive width each new variable is just a finite smooth input supported off the seam before smoothing and each new point has positive separation from the seam. These finite equations preserve the regularity lifting used by the arc induction. To spell out the extra condition, under the conjugating rotation both the point evaluation and its derivative involve a moving inverse coordinate with smooth dependence on the shape inputs off the seam. The newest narrow profiles in that rotation are finite smooth functions at this fixed width. In the regular field space \(C^{p+14,\beta}\), evaluating at such a point is differentiable in that coordinate with several spare derivatives. One derivative of the conjugated equation, the implicit inverse and the old field regularity argument therefore give the same one-step lift as for the unaugmented problem. In lifting a linear inverse with smoother right-hand side these new rows are finite scalars and their translated right sides are smooth. Iterating the one-step argument suffices. It is unnecessary to assert infinite differentiability of moving evaluation as a map on a single finite-order space. In the next shape addition the unsmoothed new support can be made disjoint from all fixed observation neighborhoods. The smoothing and re-solved positions still act on the old observations and are included in the old equation. A chamber or other global finite entry is never frozen at its unperturbed physical value without solving its equation.

This insertion can be used at every later degree. At degree \(m\) the added profiles have strong norm tending to zero in every prescribed \(C^{m-2,\beta}\) and earlier topology, by (B8), even though their \(C^{m,\beta}\) norms might grow. This smallness also holds for the old re-solution in these earlier norms. Thus for a fixed admissible smooth convergence scheme choose all required earlier error allowances before decreasing \(\delta\). The succeeding degree-\(m\) arc step can still be taken small with the new endpoint equations now in the old list. Summable earlier-norm errors, retained spectral and geometric margins, the fixed smoothing and convergence of the true physical fields give the same limit as in the arc argument, now with each additional finite row passed to the limit at its actual fixed spatial position. To enforce the stated sparsity one can require for the finite group at degree \(m\)
\(\sum_i j_i^{-1/m}\le 2^{-m}\), possible by taking the group late enough. This proves convergence for every fixed positive exponent. In particular no divergent sampling criterion is met by these added groups. The persistent reflected-wall failure is compatible with all these exact complex zeros.
