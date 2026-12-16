# NLG37-3. Uniform removal of multiple highs in a Hardy test, and its critical exponent

Use NLG37-2 and the selected symmetric levels of N241. This result keeps genuine low labels of arbitrary multiplicity. A contact is a single stopped marked pair; none of the following conditional weights are unweighted counts.

Let \(S_n\) be the measurable set of angles with exactly one distinct complex high value \(A_n\) above modulus \(1\), allowing copies of that value on different marks. Remove the \(O(n^{-8})\) exceptional set of N241 (4) and restrict further to \(|A_n|\le n^{1.04}\). Let \(r_n\,d\omega\) be the positive contact law restricted to \(S_n\) and the outcome \(y=A_n\). Thus \(0\le r_n\le C\), and \(r_n\) is zero off the indicated support. Then
\[
  \|G-\varsigma r_n A_n\|_{8/5}=o(1),\qquad
       \int r_n\,d\omega=O(D/\log n)=o(1).                           \tag{1}
\]
Here and below put the product equal to zero off the support. In particular there are Hardy boundary functions with real center \(M=2|\Re x_0|\) differing from \(\varsigma r_n A_n\) by \(o(1)\) in \(L^{8/5}\). The same approximation without \(\varsigma\) works for any fixed ordinary initial marks with center \(X_0+Y_0\), using their own positive contact densities. On a compact subset of a connected marked chart, these positive densities for different starts are comparable by constants independent of the levels. This latter assertion is for \(r_n\), not for the signed first moment.

### Proof

First we need a uniform version of the tail argument in NLG37-2, for \(R\ge n^{1.04}\) and a fixed start. In the argument there, the stopped forcing is bounded by \(e^n+C\), and the small disk Green occupation is \(O(1+D)\) as in N241. Thus one may replace \(C_n\) in the **logarithmic** history bound by \(n+C\log n\), putting the extra factor \(1+D\) into the latter log allowance. Equivalently one obtains a bound \(n+C\log n+C\sqrt{|t|}+a\) with failure \(C e^{-2a}\). For \(R\ge n^{1.04}\) take \(a=\sqrt R\). The resulting strip has width \(O(n+\sqrt R)\). This gives the uniform tail
\[
             C\exp\{-cR/(n+\sqrt R)\}+C e^{-c\sqrt R}.              \tag{2}
\]
In the range \(n^{1.04}\le R<n^2\) we use (2), with \(R/n\) in place of \(\sqrt R\) in the first exponent. The uniform \(C e^{-c\sqrt R}\) form holds for \(R\ge n^2\). In either range integration of (2) kills every fixed moment beyond \(n^{1.04}\). This argument is local in the actual history up to the first contact of either projection.

The conditional moment on \(|y|\le1\) tends to zero in every fixed finite \(L^a\), since \(F(y)=y+O(\ell)\) and the contact probability of \(\epsilon\le|y|\le1\) tends to zero for every fixed \(\epsilon>0\) by N187 and bounded contact density. The exceptional angular set of N241 on \(|y|\le n^{1.04}\) costs \(O(n^{-8+(1.04)(8/5)})\) in the \(8/5\) moment. On angles carrying distinct high values, N241 (4) gives
\[
          1+R_n\ge c\sqrt n,\qquad
          \max |y|\le C(1+R_n),\qquad
          \int R_n^{8/5}\,d\omega=o(1).
\]
For the first two inequalities apply the product bound to any two distinct highs and use the reciprocal lower-height estimate on the smaller one. Hence this whole contribution costs \(o(1)\) in the same moment. There is no summation over the potentially many values. By ordinary Jensen disintegration, a selected angular first-moment density of \(F(y)\) has its \(8/5\) moment bounded by a constant times the corresponding \(8/5\) moment before conditioning, since the contact density is bounded. Finally on \(S_n\) the error replacing \(F(y)\) by \(A_n\) is \(O(\ell)\). This proves the first estimate of (1). The second follows as in N241 (7) by separating very small highs below \(\sqrt n\) using \(R_n\) and the probability of reaching \(\sqrt n\) before \(K_n\) using the Green martingale. Formula (6) of NLG37-2 supplies the asserted Hardy approximation.

For varying fixed starts, probabilities of a given measurable family of terminal outcomes are nonnegative harmonic functions on a connected starting chart staying outside the stopping surfaces. Indeed the strong Markov property at a local disk exit gives the mean value property in that chart, and both coordinates of a fixed compact subchart stay away from zero. Harnack comparison on a finite chain of disks applies uniformly to every such event. Taking the events defining the angular restrictions of \(r_n\) and then Radon–Nikodym derivatives proves the claimed comparability. The initial motion may be used without conjugate symmetrization for this statement.

### Exact consequence and limitation

For an analytic disk test \(B_n\) with \(\|B_n\|_{H^{8/3}}\le C\), one obtains on a conjugate real start
\[
 \int \varsigma r_n A_n B_n\,d\omega
                        = M B_n(0)+o(1).                             \tag{3}
\]
Indeed (6) of NLG37-2 applies by approximation and the error in (1) costs \(o(1)\) by Hölder. This gives simultaneous control of the unselected low and multiple-valued outcomes for any such test, with no additional angular decomposition. For example, if the phases of all actual selected highs were contained in the two cones
\[
   |\Re A_n|\le \tan(\beta)|\Im A_n|,
                          \qquad 0<\beta<3\pi/16 ,
\]
then take \(p(\zeta)=\pi/2-\arg A_n\) modulo \(\pi\) in \([-\beta,\beta]\) there and zero elsewhere. Use a conjugation invariant selection of the exceptional set by deleting its conjugate too. Thus \(p\) is odd and \(B_n=\exp(iP)\) of NLG37-2 satisfies the required uniform bound with \(r=8/3\). It has \(B_n(0)=1\) and kills the real part of the entire left side of (3), a contradiction.

The indicated cones are only a check on the cost of a bounded analytic test. The true strip law permits large horizontal components; it does not entail this angular localization. In particular the absolute stopped high probability tending to zero in (1) is insufficient to drop the factor \(A_n\) in (3). This does not resolve a critical holomorphic test at exponent one.
