# The remaining ellipsoid radius from one measured angular coefficient

Fix a positive frequency \(k\), a prescribed real incident direction \(d\), and the coefficient-one plane. Suppose the positive-area focal disk of a sound-soft ellipsoid has been determined. Write \(c\) for its center, \(f\ge f_2>0\) for its two semiaxes, \(b=f_2^2/f^2\), \(\alpha=1-b\), and \(q=kf\). Work in the measured principal frame, with an arbitrary frame in the circular disk case. The single unknown confocal parameter is \(z_0=a_1/f>1\). The physical semiaxes are then
\[
            f z_0,\qquad f\sqrt{z_0^2-\alpha},\qquad f\sqrt{z_0^2-1}.
\]

**Theorem.** The following choices depend solely on the known disk, \(k\), and \(d\). For each integer \(n>8q^2+2\), choose one joint angular eigenfunction \(Y_{j(n)}\) in the cluster of degree \(n\) maximizing \(|Y_j(-d)|\) in a real orthonormal joint eigenbasis. This maximum is positive. From the one measured complex number
\[
       C_j=\int_{S^2}e^{ikc\cdot\omega}F(\omega)Y_j(\omega)\,d\omega       \tag{1}
\]
compute the normalized total radial coefficient \(U_j\) below. Its first real zero \(r_n>1\) exists. The exact reconstruction without an a priori size bound is
\[
         z_0=\max_{n>8q^2+2} r_n,\qquad
         r_n=z_0\quad\hbox{for every sufficiently large }n.              \tag{2}
\]
If \(z_0\le Z\) is known, any one preselected \(n>\max(8q^2+2,2q^2 Z^4/b)\) gives \(z_0=r_n\). Formula (1) at that degree is the only additional far-field datum needed once the disk and the bound are given.

Conversely, each fixed angular mode selected above has infinitely many larger confocal ellipsoids giving exactly the same scalar (1) as the actual one. This statement concerns physical scattering at the original \(k,d\), with the same known focal disk in every case.

The focal disk for an actual ellipsoid is recovered from the full single-plane far field in [the disk and sheet-density theorem](resume-ellipsoid-focal-disk-recovery-10.md). The angular differential identities, min-max cluster labeling, radial equation and outgoing Jost branch below are from the complete C142 proof, blob **c466ae4eac3653b03fb737d5d8f8d77c54ec2354**, §§1–3. The mode selection, the first-zero inversion and the equal-scalar examples are given here.

## A nonzero incoming coefficient in every high cluster

In the real coordinates
\[
    X(z,\omega)=c+fD(z)\omega,\qquad
    D(z)=\operatorname{diag}\bigl(z,\sqrt{z^2-\alpha},\sqrt{z^2-1}\bigr),
    \qquad z>1 ,
\]
let \(A,B\) be the commuting angular operators of C142 and write their joint eigenvalues as \(\lambda_j,\beta_j\). For the next estimate only
\[
     H=A-q^2\alpha=-\Delta_{S^2}+V,\qquad
     V=q^2(\omega_1^2+b\omega_2^2),\qquad 0\le V\le q^2
\]
is needed. Write \(d_l=l(l+1)\), and \(\Pi_l\) for spherical harmonic projection of degree \(l\). The high \(H\)-cluster \(E_n\) has dimension \(2n+1\) and lies in the disjoint interval \([d_n,d_n+q^2]\). For every \(Y\in E_n\), the spectral theorem gives
\[
    \|(-\Delta_{S^2}-d_n)Y\|_2\le 2q^2\|Y\|_2,\qquad
    \|(I-\Pi_n)Y\|_2\le (q^2/n)\|Y\|_2.                                \tag{3}
\]
The spectral gap to degree \(n-1\) is \(2n\). Thus \(\Pi_n\) maps \(E_n\) bijectively to the whole degree-\(n\) harmonic space. Fix \(w=-d\) and choose \(Y\in E_n\) with \(\Pi_nY\) the normalized zonal harmonic at \(w\), positive there. It has \(\|Y\|_2\le2\) by (3). The addition formula and weighted Cauchy–Schwarz give
\[
 \begin{split}
     |(I-\Pi_n)Y(w)|
      &\le \|(-\Delta_{S^2}-d_n)Y\|_2
          \left(\sum_{l\ne n}
           \frac{2l+1}{4\pi(d_l-d_n)^2}\right)^{1/2}\\
      &\le 4q^2\sqrt{\frac{\pi}{6(n+1)}} .                               \tag{4}
 \end{split}
\]
Indeed \((2l+1)/(l+n+1)^2\le 2/(n+1)\) and \(\sum_{p\ne0}p^{-2}=\pi^2/3\). The zonal value \(\sqrt{(2n+1)/(4\pi)}\) exceeds the last bound for \(n>8q^2+2\). Hence \(Y(w)\ne0\) and some member of any joint orthonormal basis of \(E_n\) has nonzero value at \(w\). This proves that the mode selection works for each direction, including incidence along a principal axis.

Let \(H_j^+(z)\) be the known outgoing radial solution normalized to \(z e^{-iqz}H_j^+(z)\to1\) as \(z\to+\infty\). In the convention \(s=e^{ik|x|}F(\widehat x)/(4\pi|x|)+O(|x|^{-2})\), the total radial coefficient is
\[
 \begin{split}
    P_j(z)&=\int_{S^2}e^{ikd\cdot X(z,\omega)}Y_j(\omega)\,d\omega,\\
    U_j(z)&=P_j(z)+\frac{C_j}{4\pi f}H_j^+(z).                          \tag{5}
 \end{split}
\]
In fact \(|X|=fz+c\cdot\omega+O(z^{-1})\) and \(\widehat X=\omega+O(z^{-1})\) uniformly on the real sphere. Projecting the physical scattered far field therefore gives the outgoing amplitude in (5). Projection of the exact equation separates this coefficient, and a radial outgoing solution is determined by its amplitude. The expression is determined on every real \(z>1\).

The incident coefficient has the asymptotic, for each fixed \(j\),
\[
   P_j(z)=\frac{2\pi e^{ikd\cdot c}}{iqz}
          \bigl(e^{iqz}Y_j(d)-e^{-iqz}Y_j(-d)\bigr)+O_j(z^{-2}).          \tag{6}
\]
To see this, set \(m=D(z)d/|D(z)d|\) and \(L=q|D(z)d|\). The plane factor is \(e^{ikd\cdot c}e^{iL m\cdot\omega}\). Integrate over \(s=m\cdot\omega\in[-1,1]\). The azimuthal integral of \(Y_j\) is a smooth function of \(s\) with endpoint values \(2\pi Y_j(\pm m)\). Smoothness up to the endpoints follows by rotationally averaging its smooth expansion in the tangent variables there. Twice integrating by parts gives an \(O_j(L^{-2})\) error uniformly for \(m\) near \(d\). Since \(m=d+O(z^{-2})\), \(L=qz+O(z^{-1})\), this is (6). The incoming amplitude for the selected \(j\) is nonzero. Thus \(U_j\) cannot vanish identically whatever outgoing coefficient is added.

## Disconjugacy up to the actual wall

With \(L_{ij}=\omega_i\partial_j-\omega_j\partial_i\), the real quadratic-form difference in C142 is
\[
   \lambda_j-\beta_j=
       b\|L_{13}Y_j\|_2^2+\|L_{23}Y_j\|_2^2
           +q^2\int_{S^2}(1-b\omega_3^2)|Y_j|^2 .
\]
On degree \(l\), the operator \(-L_{13}^2-L_{23}^2=-\Delta_{S^2}+L_{12}^2\) is bounded below by \(l(l+1)-l^2=l\), since the weights of rotation in the \(12\)-plane satisfy \(|m|\le l\). The rotations preserve each harmonic degree. For any normalized joint mode in \(E_n\) with \(n>8q^2+2\), (3) implies
\[
    \lambda_j-\beta_j\ \ge\ b\sum_{l\ge0}l\|\Pi_lY_j\|_2^2
       \ \ge\ b n\bigl(1-q^4/n^2\bigr) \ \ge\ \tfrac34bn.                \tag{7}
\]

Use \(t=\sqrt{z^2-1}\) and \(p(t)=z\sqrt{b+t^2}\). Writing \(U_j\) as a function of \(t\), its real radial equation is
\[
       (pU_j')'=\frac{\lambda_j z^2-\beta_j-q^2z^4}{p}\,U_j.             \tag{8}
\]
The coefficients are regular through \(t=0\). Every fixed \(U_j\) is analytic there, so its positive real zeros cannot accumulate at the endpoint. Dirichlet data on the true wall supply \(U_j(z_0)=0\). Since \(U_j\) is nonzero, its first zero \(r_n\) in \(1<z\le z_0\) exists.

If \(n>2q^2Z^4/b\), (7) gives \(\lambda_jz^2-\beta_j-q^2z^4>0\) on \(1\le z\le Z\), using \(\lambda_j\ge0\). If \(U_j\) had two zeros there, multiplication of (8) by \(\overline U_j\) and integration between them would give
\[
      \int p|U_j'|^2+
      \int(\lambda_j z^2-\beta_j-q^2z^4)|U_j|^2/p=0 .
\]
This contradicts nontriviality. Applied with \(Z=z_0\), this proves eventual equality in (2). For every other chosen cluster one still has \(r_n\le z_0\). The known-bound assertion follows by using the given \(Z\) directly.

## Infinitely many real obstacles with the same fixed modal datum

Fix one selected \(j\). The real equation and the zero at \(z_0\) imply \(U_j(z)=U'_j(z_0)R(z)\) in the \(z\) variable, where \(R(z_0)=0,\ R'(z_0)=1\) and \(R\) is real. The multiplier is nonzero by uniqueness for the regular initial value problem. In the \(z\) variable write \(S(z)=\sqrt{z^2-\alpha}\sqrt{z^2-1}\). The equation for \(R\) has first derivative coefficient \(P=S'/S\) and zeroth order coefficient \(Q=(q^2z^4-\lambda_jz^2+\beta_j)/S^2\). Therefore \(w=\sqrt S\,R\) solves
\[
           w''+\bigl(Q-P'/2-P^2/4\bigr)w=0 .
\]
The real coefficient is \(q^2+O_j(z^{-2})\), in particular at least \(q^2/2\) at large \(z\). Sturm comparison gives infinitely many distinct zeros \(z_m>z_0\) tending to infinity. At each such level the outgoing part \(C_jH_j^+/(4\pi f)\) in (5) has exactly the wall datum \(-P_j(z_m)\) for mode \(j\) of the confocal obstacle with parameter \(z_m\). The outgoing radial solution with this datum is unique by its conserved real-axis flux (equivalently by exterior Dirichlet uniqueness for this separated mode). Its coefficient for the new actual obstacle is therefore the same \(C_j\). Each \(z_m\) gives a distinct bounded smooth genuine ellipsoid at the same \(k,d\).

Thus the housing condition in the single-mode inverse statement has an exact physical role. Formula (2) removes it using arbitrarily high prescribed modes and a common true wall. The unrestricted original inverse problem for two arbitrary smooth obstacles remains **OPEN / NOT_LEAN_FORMALIZED**.
