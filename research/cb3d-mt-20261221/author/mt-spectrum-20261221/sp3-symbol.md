# The complete principal coefficient at a folded observation

Continue with **sp3-fold.md**, (F1)–(F5). In this note \(q_i(s)\) denotes the complex physical pressure \(\partial_{\nu_0}U_0\) at \(X_i(s,0)\), with \(\nu_0\) pointing into the true exterior. Set \(p_i(s)=\sqrt{g_i^{ss}(s,0)}\), where the superscript refers to the inverse surface metric, and put
\[
 c_i(s)=\int_{\mathbb R} Z^2\exp[-Z^4-p_i(s)A_i(s,0)Z^2]\,dZ,\qquad
 Q_i(s)=w(s,\phi_i)q_i(s)c_i(s).                                    \tag{S1}
\]
In a patch formulation use the weight at \(z=0\), including any integration Jacobian. Each \(c_i\) is smooth and strictly positive. For the ordinary arclength surface of revolution \(p_i=1\), with \(w=\cos\phi\) the coefficient is \(c_i q_i\cos\phi_i\). Identify each \(Q_i\) with its two real components. For \(\Lambda=(1+D_s^2)^{1/2}\),
\[
             DF(0)b=\sum_i Q_i(s)\Lambda^{-3/2}b_i+K b .          \tag{S2}
\]
Here \(K:h^r\to h^{r+3/2}\) is compact. More precisely the remainder gains two derivatives wherever these Hölder indices are nonintegral. The proof below computes the output on every high Fourier mode with arbitrary differentiable remainders. It treats the true curved exterior problem.

## 1. The boundary data

For a smooth variation \(b_i\) supported in one control, let \(u\) be the Eulerian derivative of the total field at zero. It is outgoing and solves the homogeneous Helmholtz equation on the full fixed exterior, with only the following Dirichlet data on the changed wall:
\[
   u(\mathcal X_i(s,z,-z^2 A_i))=
     z^2\chi_i(z)\,(e^{-z^4D_s^2} b_i)(s)\,B(s,z),\quad
     B(s,z)=\big(\nu_0\cdot n_i(s,z)\big)\,
                       \partial_{\nu_0} U_0(\mathcal X_i(s,z,-z^2 A_i)).
                                                                    \tag{S3}
\]
Indeed the Eulerian derivative is the material derivative of **sp3-fold.md** minus the displacement dotted with \(\nabla U_0\). The material derivative has zero boundary trace and the displacement equals \(-z^2\chi_i(e^{-z^4D_s^2} b_i)n_i\) there. On every compact fluid set the physical equation may be differentiated, and outside the deformation region the differentiated incident wave is zero. This proves (S3) with its sign. Evaluation on the observation surface is unchanged by the coordinate perturbation, so the derivative of (F1) is the integral of \(u\). In particular \(B(s,0)=q_i(s)\). Extend this calculation linearly in a Fourier test \(b_i=e^{i\kappa s}\) by combining the two real variations, with \(\kappa=2\pi n/l\). We first calculate the scalar complex output operator on real controls and take its two real parts after Fourier synthesis.

## 2. A curved boundary construction for high frequency

Omit \(i\) temporarily. Straighten the *actual* wall by
\[
      t=y+z^2 A(s,z),\qquad t\ge0\quad\text{on the fluid side}.
\]
Thus the observed torus has \(t=z^2 A(s,z)\). In this chart write the full Helmholtz operator as
\(L=\sum a_{jk}\partial_j\partial_k+\sum b_j\partial_j+k^2\).
All coefficients are smooth. The metric at \(z=t=0\) has the normal direction orthogonal to both tangents and normal length one, because the first derivatives of \(z^2A\) in \(s,z\) vanish there. Hence at that locus
\[
              a_{tt}=1,\quad a_{ts}=a_{tz}=0,\quad a_{ss}=p(s)^2 .
\]
The \(s,z\) cross term need not vanish.

For \(\lambda=|\kappa|>0\), \(\sigma=\operatorname{sign}\kappa\), introduce
\[
        \varepsilon=\lambda^{-1/2},\qquad Z=z/\varepsilon,\qquad
        T=t/\varepsilon^2.
\]
The carrier is \(e^{i\kappa s}\). After conjugation by that carrier and division by \(\lambda^2\), the operator is obtained by replacing each derivative by
\[
       \partial_s\mapsto i\sigma+\varepsilon^2\partial_s,\qquad
       \partial_z\mapsto\varepsilon\partial_Z,\qquad
       \partial_t\mapsto\partial_T
\]
in the second-order terms. First-order terms have an additional \(\varepsilon^2\) and the zero-order term a factor \(\varepsilon^4\). Evaluate coefficients at \((s,\varepsilon Z,\varepsilon^2 T)\). Expansion in \(\varepsilon\) to any fixed order gives
\[
                L_0+\varepsilon L_1+\cdots,\qquad
                L_0=\partial_T^2-p(s)^2 .                          \tag{S4}
\]
Each \(L_j\) is a differential operator with smooth periodic \(s\)-coefficients polynomial in \(Z,T\). In particular the angular derivatives, lower-order metric terms and Helmholtz term occur in this recursion.

Seek the trial solution
\[
 u_{\rm app}=e^{i\kappa s}\varepsilon^2\,
        \chi_0(z,t)\sum_{j=0}^{N}\varepsilon^j V_j(s,Z,T) .          \tag{S5}
\]
Here \(\chi_0\) is supported inside the collar and equals one near the whole contact curve. In (S3) expand \(B(s,\varepsilon Z)\) in \(\varepsilon\), writing its coefficients as \(B_j(s,Z)\), so \(B_0=q\). For order \(j\) require
\[
 \begin{split}
 L_0 V_j&=-\sum_{a=1}^j L_a V_{j-a},\\
 V_j(s,Z,0)&=Z^2 e^{-Z^4} B_j(s,Z),\qquad V_j\to0\quad(T\to\infty).
 \end{split}
\]
In particular
\[
                       V_0=q(s) Z^2 e^{-Z^4-p(s)T}.
\]
Every \(V_j\) is \(e^{-Z^4-p(s)T}\) times a polynomial in \(Z,T\) with smooth \(s\) coefficients, possibly depending on \(\sigma\). Indeed all the differentiated sources have this form. After the exponential is removed, the equation in \(T\) is \(P''-2p P'=Q\). Solving for the polynomial \(P'\) by descending coefficients is possible because \(p\) has a positive lower bound, and its integration constant in \(P\) is fixed by the boundary value.

We justify this expansion for the true global solution. For every fixed integer \(j_0\ge0\), on any such trial the residual after division by the carrier and the scale \(\varepsilon^2\lambda^2\) is bounded by
\[
           C_{j_0,N}\varepsilon^{N+1}
                   (1+|Z|+T)^{M_{j_0,N}}e^{-c(|Z|^4+T)}
\]
through \(j_0\) derivatives in \(s,Z,T\), after slightly reducing \(c>0\). Taylor's formula for \(a(s,\varepsilon Z,\varepsilon^2 T)\) gives this bound after multiplication by the exponential-polynomial factors; the same reasoning applies to differentiated coefficients. Derivatives of \(\chi_0\) act only where \(|z|\) or \(t\) is bounded below and produce faster-than-power errors. The boundary residual after removal of \(e^{i\kappa s}\varepsilon^2\) has the same bound at \(T=0\), since \(\chi_i\) and \(\chi_0(\,\cdot\,,0)\) equal one near zero. Outside the support of the construction any leftover boundary data are exponentially small. In physical coordinates one derivative costs at most \(\varepsilon^{-2}\), including the carrier. Therefore for every prescribed \(a_0,M_0\), choosing \(N\) sufficiently large makes the physical volume and trace residuals both \(O(\lambda^{-M_0})\) in \(C^{a_0}\).

Extend (S5) by zero off the collar. Subtracting it from the true solution gives an outgoing problem on the fixed full body. The smooth boundary residual may be lifted into a fixed collar by a smooth cutoff constant along normals at the wall. The lift costs a fixed finite number of derivatives in the volume source. Apply the same fixed-domain inverse as in **sp3-fold.md** §3 to this compactly supported source. By choosing the initial \(a_0,M_0\) large enough, the correction is \(O(\lambda^{-M})\) in any specified \(C^a\) norm on the whole compact observation torus. In particular no other branches or distant scattered return have been dropped without a bound.

## 3. Integration and compact remainder

At observation \(T=Z^2 A(s,\varepsilon Z)\), \(dz=\varepsilon dZ\). Insert (S5) and expand \(A\), the weight, and all coefficients at \(\varepsilon=0\). Every fixed number of \(s\) derivatives costs only a polynomial in \(Z\) after the carrier is removed. The estimates follow by Taylor's formula under an integrable bound \(C(1+|Z|)^M e^{-c|Z|^4}\), since \(A>0\) on the chosen chart. Thus for every fixed \(L,a\) the output on a nonzero high mode is
\[
 e^{i\kappa s}\left[
  \lambda^{-3/2}Q_i(s)+\sum_{j=1}^{L}\lambda^{-(3+j)/2} C_{j,\sigma}(s)
                  +E_\kappa(s)\right],\qquad
 \|E_\kappa\|_{C^a}\le C_{a,L}\lambda^{-(4+L)/2}.                   \tag{S6}
\]
All \(C_{j,\sigma}\) are smooth. The global residual estimate in §2 is taken with enough extra powers to absorb differentiation of the removed carrier. The leading term is exactly (S1). The angular integration is with \(d\phi\); no surface density factor is inserted in this observation. In cylindrical coordinates the full radial dependence has already entered the coefficients of (S4).

For a smooth factor multiplying a one-sided multiplier \(\mathbf 1_{\{\pm\kappa>0\}}|\kappa|^{-d}\) on the circle, the map \(h^s\to h^{s+d}\) is bounded when both exponents are positive and nonintegral. A direct proof uses the dyadic kernel estimate in **sp3-fold.md** §2 on each enlarged band, with sup norm cost \(O(L^{-d})\) and its \(j\)-th derivative cost \(O(L^{j-d})\). Summing derivatives and taking first differences at the reciprocal scale gives the Hölder estimate; use smooth density for the little spaces. The same proof applies to a multiplier with symbol derivatives of order \(j\) bounded by \(C_j|\kappa|^{-d-j}\) away from zero, also with negative \(d\). Low modes have finite rank. The difference between \(|\kappa|^{-3/2}\) and \(\langle\kappa\rangle^{-3/2}\) has order \(-7/2\). In (S6) the explicit terms after the first have order at most \(-2\). For the final error, take \(a>s+2\) an integer and \(L\) so large that the physical-mode \(C^a\) norms of \(e^{i\kappa s}E_\kappa\) are summable. This part then maps bounded functions to \(C^a\), since their Fourier coefficients are bounded. The remainder gains at least two derivatives for \(s=r\). Its inclusion in \(h^{r+3/2}\) is compact. Equation (S2) follows first for smooth controls, then for the full real Banach space by density and (F3).
