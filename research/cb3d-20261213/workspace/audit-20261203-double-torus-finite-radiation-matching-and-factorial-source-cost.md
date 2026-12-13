# Matching the second toroidal eigenstate at finitely many far angles costs factorial source growth

## Statement

Fix \(k=1\), \(d=e_3\), \(M>0\), and \(\lambda\in\mathbb R\). Set \(c=1/(8\pi^2)\). One can place the two strictly nested finite-radius tori from the [isolated double crossing](./audit-20261203-isolated-double-toroidal-crossing-and-oblique-plane-gap.md) in a fixed compact housing with positive wall separation, such that the following facts hold together.

* A real smooth source \(q\) in one fixed smaller solid torus has FF4 pattern \(h(\omega)=\int q(y)e^{-i\omega\cdot y}\,dy\). Its actual outgoing wave is \(s_q\). The candidate \(U=e^{iz}+iM(s_q+\lambda Hh)\), \(Hh(x)=\int_{S^2}e^{i\omega\cdot x}h(\omega)\,d\omega\), has its real part \(W=\cos z-(cM/2)Hh\) zero on the two complete regular walls. Neither wall has a horizontal mirror. The actual three-dimensional shell has exactly two real axial eigenfunctions at \(1\). Besides \(W\), take its normalized, oriented orthogonal state \(v\). Its FF4 layer pattern \(h_v=-\widehat{\partial_{\nu_C}v}=-\widehat{\partial_{\nu_D}v}\) has \(\Re h_v(d)>0\) after the orientation choice.
* For any finite list of far-field latitudes there is a single real \(\beta>0\) such that \(Mh=\beta h_v\) at all listed latitudes **and** at the actual forward pole \(d\), as an equality of complex numbers. The compact source also satisfies the scalar optical identity \(\Re h(d)=(cM/2)\|h\|_2^2\). On any preassigned finite sets of meridian polar angles on the two walls, the full \(U\) vanishes on the corresponding circles. If desired, one may also require \(\Im U+(2\lambda/c)W=\beta v\) on any finite set of distinct circles in a fixed open subregion of the shell common to the whole construction.
* There is a constant \(\kappa>0\), independent of all finite test sets, for which the same true radiative state satisfies
\[
              \inf_{\gamma\in\mathbb R}
                   \|Mh-\gamma h_v\|_{L^2(S^2)}\ \ge\ \kappa .
                                                                    \tag{1}
\]
Consequently the first full angular membership test for a genuine match already fails. For the equispaced polar angle sample \(\omega_\ell=(\sin(2\pi\ell/N),0,\cos(2\pi\ell/N))\), \(0\le\ell<N\), exact matching of the two patterns above requires
\[
        \log\big(1+\|q\|_{(C^j)^*}\big)
                  \ \ge\ \tfrac12 N\log N-O_j(N)                   \tag{2}
\]
for each fixed nonnegative integer \(j\). The norm is the distribution norm on a fixed compact neighborhood of the source torus. The same lower bound holds for sources in this construction when the root-mean-square angular sample residual tends to zero and \(\beta\) remains bounded. Each \(N\) admits realizations satisfying the exact finite conditions. The constants in (1) and the geometric and support bounds in (2) use one fixed finite major radius and one fixed frequency.

## Proof

**Orientation and a lower bound for the exact angular test.** Use the isolated planar sign-changing double eigenvalue and the two normalized real meridian states \(W_*,v_*\) constructed in the linked proof. The planar compact Fourier trace of \(-\partial_{\nu_C}v_*\) on \(S^1\) is not identically zero. If it vanished, the outgoing inner single layer would be zero outside. Its interior zero-trace solution would be a multiple of the positive ground state \(W_*\), and its conormal jump would give the same multiple of the shell Cauchy data of \(W_*\) for \(v_*\). This contradicts orthogonality. Its angular trace is analytic, so one can choose a planar direction \(e\) oblique to both ellipse axes at which the complex Fourier trace is nonzero. Rotate the templates to send \(e\) to the vertical. Translate their center to a height \(z_0\) so that \(\cos z_0,\sin z_0\) are both nonzero and the real part of the rotated forward Fourier trace times \(e^{-iz_0}\) is nonzero. These choices exclude only a discrete set of heights. Orient \(v_*\) to make the real part positive.

The disk \(B\) is centered on the translated planar ellipse. In its centered axis coordinates, \(\cos(z_0+e_1y_1+e_2y_2)\) has four nonzero projections with respect to the two axis reflections. On the other hand \(W_*\) and
\[
               I_* = S_2^{\mathrm{Im}}\partial_{\nu_{D_*}}v_*
\]
each have a single reflection character. They are independent on \(B\). For completeness \(I_*\) is a constant times the Herglotz wave of the nonzero compact Fourier trace just proved, also equal to the outer trace by the shell Green formula. If \(I_*\) were proportional to \(W_*\) on \(B\), analyticity and injectivity of the Herglotz transform would make the angular density of \(W_*\) proportional to this same nonzero Fourier trace. But their real Hilbert pairing is the integral of the vanishing \(W_*|_{\partial D_*}\) against \(\partial_{\nu_{D_*}}v_*\), hence zero. Therefore
\[
           \operatorname{dist}_{L^2(B)}
               (\cos z,\operatorname{span}_{\mathbb R}\{W_*,I_*\})>0 .
                                                                    \tag{3}
\]

Take the actual pinned three-dimensional bent shells in a sufficiently small interval \([a,b]\) about the planar crossing, with a sufficiently large finite \(R\) and small \(C^5\) field error as in the linked note. A real unit vector in the orthogonal line to \(W\) in the rank-two cluster has a continuous orientation: in fixed meridian coordinates project the transported \(v_*\) to that line and divide by its norm, which stays bounded below. This is well-defined on the full parameter and control range, including where its eigenvalue differs from \(1\). There define \(h_v=-\widehat{\partial_{\nu_C}v}\) from the actual inner meridian conormal at frequency \(1\); the identical outer formula is used only where the companion eigenvalue is \(1\). With \(\psi=\sqrt{2\pi(R+u)}\,v\) the meridian representative, one has
\[
 {h_v(d)\over\sqrt{2\pi R}}
      =-\int_{\partial C_{\rm mer}}\sqrt{(R+u)/R}\,
                         \partial_\nu\psi\,e^{-iz}\,ds .
                                                                    \tag{4}
\]
This tends to the rotated translated forward planar Fourier trace along sequences with \(R\to\infty\), \(f\to f_c\), and field error tending to zero, by the boundary compactness in the linked proof. Therefore one can choose the whole small interval, finite \(R\), and uniform geometry tolerances so \(\Re h_v(d)\) stays positive with a fixed lower bound, even away from the exact crossing.

At every actual double crossing in this range, the span of \(W\) and \(S_D^{\sin}\partial_{\nu_D}v\) stays a fixed positive distance from \(\cos z\) in \(L^2(B)\). This is the same compactness argument as (3): the two spanning vectors, after separate nonzero rescalings, converge to its independent \(W_*,I_*\) by the three-dimensional ring kernel limit. If no such uniform choice of neighborhood and radius existed, a convergent sequence in successively smaller neighborhoods with \(R\to\infty\) would contradict (3). There is a direct conversion to (1). At the crossing, \((c/2)Hh_v=-S_D^{\sin}\partial_{\nu_D}v\), while \((cM/2)Hh=\cos z-W\). On the real disk \(B\), \(\|Hg\|_{L^2(B)}\le\sqrt{4\pi|B|}\,\|g\|_{L^2(S^2)}\). Thus (3) and its physical perturbation bound give (1), uniformly for all finite data used to construct the actual walls.

**Continuous finite interpolation by actual sources.** Choose the continuous family \(g_f\) of base angular densities from the corrected placement of the planar templates in the [compact-source crossing construction](./audit-20261203-mathieu-spectral-flow-physical-two-phase-toroidal-seed.md). The real base field \(\cos z-(cM/2)Hg_f\) already approximates the required planar wave throughout the enclosing meridian disks, keeping the three regular radial graphs. Since a translated ellipse is star-shaped about its translated center, use polar angles about that center. Let \(x_l(f)\) be the distinct receiver circles on the first and third base graphs selected by their prescribed angles. Let \(y_i\) be any additional interior receiver circles as in the statement. They stay distinct from the wall receivers, the symmetry axis and the source torus. All sources below are real, axial, smooth and compactly supported in that same fixed source torus.

Write \(u=\omega\cdot d\). For a real zonal source \(h(-u)=\overline{h(u)}\); a positive polar cosine, including \(1\), allows an unrestricted complex value, and \(u=0\) allows a real value. Collapse repetitions and conjugate tests. Include \(u=1\) among the independent tests. At one more \(u_0\in(0,1)\) distinct from them assign \(h(u_0)=\zeta_0\ne0\) outside the finitely many mirror lines for this housing, exactly as in the linked compact-source construction. This single extra coordinate removes all horizontal mirrors.

For each \(f\) impose the following linear conditions, using parameters \(\eta_j\) in the real or complex coordinates just specified and real \(b_i\):
\[
 \begin{split}
  Hh(x_l)&=Hg_f(x_l),&
  \Re s_q(x_l)&=-\sin z_l/M-\lambda Hg_f(x_l),\\
  Hh(y_i)&=Hg_f(y_i),&
  \Re s_q(y_i)&=b_i,\\
  h(u_j)&=\eta_j,& h(u_0)&=\zeta_0 .                              \tag{5}
 \end{split}
\]
On any prescribed compact parameter box these conditions have continuous source selections \(q_{f,\eta,b}\) whose \(h\) are uniformly as close as desired to \(g_f\) in \(L^2\). Here is the finite-coordinate justification. Reversible zonal \(L^2\) far fields, the real near-source outputs at all receivers, and the independent far angular point values have joint dense real range. In a real annihilator the physical near-source terms have separate, nonzero real logarithmic singularities on the distinct receiver circles, whereas the other fields are entire. Their coefficients vanish by continuation from the source torus and inspection near each ring. Fourier injectivity then separates the \(L^2\) angular term from the singular latitude distributions, including real and imaginary coordinates at one member of each antipodal pair and the single real equatorial coordinate. The additional bounded functionals \(h\mapsto Hh(x_l),Hh(y_i)\) are independent: a relation would give zero far field for a signed sum of the corresponding real uniformly charged circles, ruled out by Rellich and the same local logarithms. Thus the choice of \(g_f\) is consistent with those bounded functionals, and the other indicated outputs may be freely set with arbitrarily small \(L^2\) error. Approximating and then correcting with preimages of a basis of the complete finite-coordinate space gives exact (5). At any fixed parameter such a basis stays invertible on nearby \(f\)'s, so it corrects changed targets continuously there. A partition of unity on the compact parameter box times \([a,b]\) gives the asserted continuous source family. This argument only needs finitely many sources for each particular list of tests. Its \(L^2\) accuracy can be made independent of the size of the prescribed compact box; the norms of the actual compact sources need not be uniformly bounded.

Taking the angular approximation sufficiently close preserves the uniform crossing geometry above and a uniform bound \(0<\|h\|_2\le H_0\), where the upper bound is fixed in advance from \(g_f\). For example a uniform positive lower bound also follows by first choosing the initial wave on a whole disk where it differs from \(\cos z\); positivity at each parameter is enough below. Write \(\Lambda(f,\eta,b)\) for the eigenvalue on the continuous orthogonal line. For every parameter \(\Lambda-1\) retains the chosen opposite endpoint signs at \(a,b\). Define the scale
\[
     \beta(f,\eta,b)=\frac{cM^2\|h\|_2^2}{2\Re h_v(d)} .           \tag{6}
\]
It is continuous, positive and uniformly bounded. Define new values for the finite coordinates by
\[
 \eta_j'=\beta h_v(u_j)/M,\qquad
 b_i'=\frac{\beta v(y_i)-\sin z_i-M\lambda Hh(y_i)
                             -(2\lambda/c)W(y_i)}M .                \tag{7}
\]
The total number of tests can vary between constructions. For a fixed \(R\) all right hand sides fit in a fixed coordinatewise bound independent of that number: the normalized shell state and its boundary derivative are uniformly bounded by the meridian cluster estimates, its layer pattern is bounded in sup norm by surface area times the conormal bound, and (4) bounds the denominator in (6) below. Also \(\|h\|_2\le H_0\) controls \(Hh,W\). Therefore take a closed coordinate cube of side larger than twice this prior bound, and use (5) with its prescribed \(L^2\) accuracy throughout this cube. This order of choices avoids an assumption of uniform source-size bounds. Conjugation symmetry ensures that (7) stays in the appropriate coordinatewise real forms.

Let \(\sigma\) be the common sign of \(\Lambda-1\) at the upper endpoint of the parameter interval. On the product of \([a,b]\) with the cube, the map sending controls to (7) and sending \(f\) to the projection onto \([a,b]\) of \(f-\sigma(\Lambda-1)\) is continuous and preserves the product. Brouwer gives a fixed point. Neither endpoint can be fixed in its first coordinate, by the two strict signs, so \(\Lambda=1\). At the fixed controls (7), the angular outputs of the source agree with the true shell radiation at the stated scale. The real part at \(d\), using (6), is precisely the optical identity. Equations (5) and (7) give all the stated near-field identities on the true circles, since the base wall receivers stay on the same simple radial graphs. The optical identity uses the full angular \(L^2\) norm of the compact source pattern; the strict residual in (1) persists.

**Source growth.** The radius \(R\) and the bounded source and wall housings now stay fixed. Along the complex polar direction \(\omega(\theta)=(\sin\theta,0,\cos\theta)\), \(|\Im\omega(\theta)|=\sinh|\Im\theta|\). Choose \(L\) greater than the spatial norms on these compact housings and on the fixed source-norm neighborhood. On either boundary of the angular strip \(|\Im\theta|\le s\), \(s\ge1\), derivatives of \(e^{-i\omega(\theta)\cdot y}\) with respect to \(y\) through order \(j\) cost at most \(C_j e^{js}\exp(L\sinh s)\). The \(L^1\) norms of the physical inner conormals of the normalized companion stay bounded at the fixed \(R\). Hence the entire \(2\pi\)-periodic difference \(D(\theta)=Mh(\omega(\theta))-\beta h_v(\omega(\theta))\) is bounded on that strip by
\[
                  C_j(1+\|q\|_{(C^j)^*})\,e^{js+L\sinh s} .        \tag{8}
\]
Here (6) bounds \(\beta\); for exact matched forward samples, (4) and \(\beta h_v(d)=Mh(d)\) also bound \(|\beta|\) by a constant times \(\|q\|_{(C^j)^*}\) whenever needed.

Shifting the Fourier contour to height \(s\) gives the factor \(e^{-|m|s}\) at frequency \(m\). If \(D\) vanishes at the equispaced \(N\) samples, the low Fourier coefficients in any \(N\) consecutive classes centered at zero are the negatives of the sums of their high aliases. Their total absolute value is bounded by the sum of absolute high coefficients. Consequently \(\|D\|_\infty\) is at most a constant times (8) times \(e^{-sN/2}\), uniformly for \(s\ge1\). From (1), \(\|D\|_\infty\ge\kappa/\sqrt{4\pi}\). More generally discrete Parseval gives
\[
 \|D\|_{L^2(d\theta/(2\pi))}
     \le \left(N^{-1}\sum_\ell |D(2\pi\ell/N)|^2\right)^{1/2}
            +C_j(1+\|q\|_{(C^j)^*})e^{js+L\sinh s-sN/2}.
\]
Its left side has a positive lower bound by (1), since zonal spherical area on this parametrized meridian is bounded above by a constant times \(d\theta\). Take \(s=\log(N/(L+1))\), for sufficiently large \(N\). Then \(L\sinh s\le N/2\). Taking logarithms proves (2), also for approximate samples as stated. The count \(N\) refers to the full \(2\pi\)-periodic polar grid; zonality and real antipodal symmetry may make some of its observations redundant.

This construction identifies both the exact finite-data realizability and the loss of compactness in physical source norms, at actual double eigenvalues and positive wall separation. The full incident-plane residual remains strictly positive on this family.
