# The two physical quadratures have a quantitative lower bound in an arbitrary material collar

## Statement

Let \(C\) be an original smooth three-dimensional sound-soft body in a ball of radius \(R\), with connected material, entire one-sided wall and own fluid. Use the one prescribed unit plane \(p=e^{ikd\cdot x}\), \(k>0,\ |d|=1\), and let \(F\) be its physical full complex far amplitude in the convention \(e^{ikr}/(4\pi r)\). For \(0<\delta\le R\), put \(A=\{\delta/4<{\rm dist}(x,\bar C)<3\delta/4\}\). There are absolute constants \(c>0\) and \(C_0\ge2\) such that, with \(N=\lceil C_0(1+k\|F\|_{L^2(S^2)})\rceil\),
\[
 \inf_{\alpha\in\mathbb R}\|\operatorname{Re}(e^{-i\alpha}U_C)\|_{L^2(A)}
 \ \ge\ b=\frac{c\,\delta^2}{\sqrt R(1+k\delta)}
        N\left(\frac{\min(1,k\delta)}{C_0 N}\right)^{2N}.             \tag{1}
\]
The square of the left side is the smaller eigenvalue of the real \(2\times2\) Gram matrix on \(A\) of \({\rm Re}\,U_C\) and \({\rm Im}\,U_C\). The bound uses no numerical lower estimate on a wall conormal and no bound on curvature, genus or trapping.

Suppose another original body \(D\) strictly encloses \(\bar C\) with clearance at least \(\delta\) and has exactly the same column at this frequency. Let \(W=D\setminus\bar C\). On the real \(k^2\) Dirichlet eigenspace of \(W\) consider restriction from \(L^2(W)\) to \(L^2(A)\). Its second singular value \(s_2\), defined as zero if the eigenspace has dimension less than two, satisfies
\[
       s_2^2\,[M_D(o)-M_C(o)]\ge 2k^2 b^2,\qquad
       M_j(o)=\int_{\partial j}(x-o)\cdot\nu_j\,|\partial_{\nu_j}U_j|^2\,dS. \tag{2}
\]
If \((x-o)\cdot\nu_C\ge0\) on the inner wall, (2) implies \(s_2^2 M_D(o)\ge2k^2 b^2\). At a fixed measured column and fixed positive \(k,\delta,R\), arbitrarily nearly real physical totals on the full collar are consequently excluded in absolute norm for every possible original body producing that column.

## Proof

Use a cutoff \(\eta\) obtained by mollifying a linear ramp of the distance to \(\bar C\) between \(3\delta/8\) and \(5\delta/8\) with a nonnegative mollifier of radius \(\delta/16\). It is zero for distance \(\le5\delta/16\), one for distance \(\ge11\delta/16\), with derivatives of orders \(j=1,2\) bounded by absolute \(c_j\delta^{-j}\); their supports lie in \(A\). Fix \(x_0\in\bar C\). For every total \(V=I+s\) in the exterior of \(C\) with an entire Helmholtz incident \(I\) and outgoing remainder, if \(V\) is smooth on the cutoff support, free-space representation of \(\eta V\), extended by zero, gives
\[
 -I(x)=\int V(y)\,[\Phi_k(x-y)\Delta\eta(y)
                      +2\nabla_y\Phi_k(x-y)\cdot\nabla\eta(y)]\,dy
       \quad (|x-x_0|\le\delta/16).
\]
Indeed \(P_k(\eta V)=-V\Delta\eta-2\nabla\eta\cdot\nabla V\) for \(P_k=-\Delta-k^2\); integration by parts in the outgoing potential gives the displayed expression. On its support \(\delta/4\le |x-y|\le4R\), so direct radial integration bounds \(\|\Phi_k(x-\cdot)\|_2\le c\sqrt R\) and \(\|\nabla\Phi_k(x-\cdot)\|_2\le c(k\sqrt R+\delta^{-1/2})\). Thus
\[
 \sup_{|x-x_0|\le\delta/16}|I(x)|
       \le c\sqrt R(\delta^{-2}+k/\delta)\|V\|_{L^2(A)}.              \tag{3}
\]

The real field \(V_\alpha={\rm Re}(e^{-i\alpha}U_C)\) has an entire incoming field
\[
 I_\alpha(x)=\tfrac12(e^{-i\alpha}p(x)+e^{i\alpha}\overline{p(x)})
       +\int_{S^2}e^{ik\omega\cdot x} f_\alpha(\omega)\,d\omega,\qquad
 f_\alpha(\omega)=-\frac{ik}{16\pi^2}e^{i\alpha}\overline{F(-\omega)} .
\]
For a smooth angular density \(f\), the ordinary stationary phase expansion of its plane-wave integral at \(r\theta\) is \((2\pi/(ikr))(e^{ikr}f(\theta)-e^{-ikr}f(-\theta))+O(r^{-2})\), with the differentiated expansion as well. This follows by the two nondegenerate stationary points \(\omega=\pm\theta\). The displayed density cancels exactly the incoming spherical part of \(V_\alpha-I_\alpha\), which is therefore outgoing. The density is smooth by the compact-source far-field representation. It has norm \(M=k\|F\|_2/(16\pi^2)\).

After translation by \(x_0\), \(I_\alpha\) is a plane-wave integral with angular measure \(a\delta_d+\bar a\delta_{-d}+\tilde f\,dS\), with \(|a|=1/2\) and \(\|\tilde f\|_2=M\). With orthonormal spherical harmonics let \(P_{[N,2N]}\) collect all coefficients of degrees \(N,\ldots,2N\). By parity and the addition theorem, the squared norm of the degree-\(n\) coefficients of the two atoms is \((2n+1)|a+(-1)^n\bar a|^2/(4\pi)\). For one even and one odd index the two modulus squares sum to \(4|a|^2=1\). Hence the coefficient block of the atomic pair has norm at least \(c_2 N\), uniformly in its phase for all \(N\ge2\). The translated smooth density contributes a block of norm at most \(M\). Taking \(C_0\) large enough gives a combined block of norm at least \(c_2 N/2\).

Set \(r=\min(\delta/16,1/(2k))\) and \(s=kr\). On \(x_0+rS^2\) the corresponding degree-\(n\) block of the wave is multiplied by \(4\pi i^n j_n(s)\) by the plane-wave expansion. For \(0<s\le1/2\), the alternating power series of the spherical Bessel function gives \(j_n(s)\ge s^n/[2(2n+1)!!]\) for every \(n\). The first relative correction is \(s^2/[2(2n+3)]\) and the subsequent ratios decrease. Since \((2n+1)!!\le(2n+1)^n\), all \(N\le n\le2N\) satisfy
\( j_n(s)\ge \tfrac12[\min(1,k\delta)/(C_0 N)]^{2N}\)
on increasing the absolute \(C_0\) also in the radius and factorial estimate. Parseval on the sphere and \(\sup |I_\alpha|\ge(4\pi)^{-1/2}\|I_\alpha(x_0+r\,\cdot)\|_2\) now give the desired lower bound in (3).

At a nested equality, exterior uniqueness gives \(U_C=U_D\) throughout the exterior of \(D\). Both real phases of \(U_C|_W\) are therefore real Dirichlet eigenfunctions, independent by (1). In their two-dimensional real span choose a phase \(v={\rm Re}(e^{-i\alpha}U_C)\) orthogonal in \(L^2(W)\) to a first right singular vector of the restriction on the entire eigenspace. Such a phase exists by one real linear equation in \((\cos\alpha,\sin\alpha)\). Then \(b\le\|v\|_{L^2(A)}\le s_2\|v\|_{L^2(W)}\le s_2\|U_C\|_{L^2(W)}\). The shell Rellich identity, obtained by the second Green formula with \((x-o)\cdot\nabla U_C\) and \(\bar U_C\), is \(2k^2\|U_C\|_{L^2(W)}^2=M_D(o)-M_C(o)\). It proves (2) with both complete walls and the indicated orientation. The weaker outer-only inequality uses \(M_C(o)\ge0\) under the stated support condition.
