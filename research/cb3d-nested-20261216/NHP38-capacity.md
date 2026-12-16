# NHP38-5. Per-projection high probabilities and capacity transfer between the two meridians

Use the genuine one-axis-puncture continuation, both real meridian curves when invoked, and NHP38-1–4. Levels are common and averaged as in those notes. Keep \(h=(2q-\log N)/k\), \(K=K_q\), \(d=\operatorname{cap}K,\ g=g_K\), \(s(t)=\tanh(\pi t/4),\ \psi(t)=\sqrt{t/s(t)}\), and put
\[
                \Lambda_q=\log(h/d)+2\log\psi(0)
                          =\log(4h/(\pi d)).
\]
For the original projection \(Y\), let \(H_Y\) be the event that at the first common short stop the projections satisfy \(|Y|>1\), so that \(X\) contacts. Use \(S=s(\Re(Y/h)-ij)\) with the winning sign \(j\) at the contacting coordinate. On the opposite event \(H_X\), exchange the roles; the two events are disjoint. Write \(m\) for circle Haar probability measure. For every bounded piecewise Lipschitz \(f\) as in NHP38-4,
\[
 \boxed{\displaystyle
     \mathbb E_q[{\bf1}_{H_Y} f(S)]
              =\frac{g(Y_0)}{\Lambda_q}\int f\,dm
                              +o(N^{-0.503}).}                       \tag{1}
\]
The same holds separately for \(X\). As usual the errors are in the mean of absolute values over \(q\) on selected blocks, with uniform bounds for bounded test norms, and compact regular starting coordinates. This is a positive single-pair law. There is no summation over all high labels of a fiber, and there is no hypothesis identifying the winner on the other projection. In particular the two winning signs receive half the displayed main mass each.

## 1. The harmonic test with constant bank value

We first record that the unselected-level version of the low estimate NLG37-1 gives
\[
             \mathbb E_q {\bf1}_{L} g(Y)=O((\log N)^2/N).           \tag{2}
\]
In that proof, without its logarithmic density selection, use \(G_N=\sup_{K_{N/2}}g_{K_{2N}}\le C+D_{2N}\) by the logarithmic potential representation and the size of \(K_{N/2}\). The effective thickness \(\eta=\max(2G_N/N,N^{-2})\) is now \(O((1+D_{2N})/N)\). All of §§2–3 of NLG37-low apply unchanged: the arc depth \(A\eta\) still tends to zero, its reciprocal is at most polynomial and \(1/\eta\) grows faster than \(\log N\). In estimating the earlier part below radius \(1/2\) in (9) there, replace \(e^{-N/2}\) by \(e^{-\min(N/2,1/(2\eta))}\), still smaller than every inverse power. The final bound there is \(O(\eta\log(1/\eta)+D_q\eta)\), proving (2). In particular averaging the whole selected block does not require a separate deletion of the other levels.

In the projected exterior inside the temporary strip of NHP38-4 set
\[
           U(Y)=g(Y)-2\log|\psi(Y/h)/\psi(0)|.
\]
This is harmonic up to the stop and has start value \(g(Y_0)+O(N^{-2})\) by evenness at zero. It is bounded by \(C\log N\) in the whole stopped domain. In fact for \(|Y|\gtrsim h\) the difference cancels the growth at infinity and \(|s(Y/h)|\) stays bounded away from zero; on bounded scaled coordinates use \(g\le C+\log^+(|Y|/d)\) and the nonvanishing quotient. Take the temporary lines at \(1+N^{-0.505}\) times the half-width \(h\). Their earlier occurrence costs \(o(N^{-0.495\cdot1.02})=o(N^{-0.5049})\) by the overshoot control in NHP38-1. With the logarithmic bound this is \(o(N^{-0.503})\). The same deletion is harmless for bounded ideal statistics.

Off \(H_Y\), either \(Y\) is the contacting coordinate, or both coordinates are low. The mean error in replacing \(U(Y)\) by zero is \(o(N^{-0.503})\) by (2) and the expansion of \(\psi\) on \(|Y|\le1\). On \(H_Y\), whenever \(|Y-Y^\flat|<c h\) with a fixed small \(c\) and \(Y^\flat=\Re Y-ijh\), use
\[
            U(Y)=\Lambda_q+\log|s(Y/h)|+O(\ell/N).
\]
This follows by the expansion at infinity in the planar variable, as here \(|Y|\ge c' h\). The log term is bounded by \(C |Y-Y^\flat|/h\) by its value zero at the bank and the uniform derivative bound away from zero. Its averaged expectation on that part is \(o(N^{-0.503})\) by NHP38-1. On the complementary high event use the rough bound \(C\log N\) for the error and probability \(o(N^{-0.503})\) by NHP38-1 (2). These prove
\[
    |\Lambda_q \Pr_q(H_Y)-g(Y_0)|=o(N^{-0.503}\log N)
\]
in level-averaged mean absolute error. As \(\Lambda_q\asymp\log N\), this proves (1) for constants. It identifies the short test's actual capacity correction including the strip factor \(4/\pi\).

## 2. The rest of the positive law

For the Lipschitz part of \(f\), take its disk Poisson extension. It is uniformly Hölder of exponent \(0.999\) by the Cauchy estimates in NHP38-4. Evaluate it at \(\lambda s(Y/h)\), \(\lambda=1-C N^{-0.505}\), with \(C\) sufficiently large for the temporary lines. At the start and on \(|Y|\le1\) its value is \(\int f\,dm + O(1/N)\), by the interior gradient bound. At the high contacts its averaged replacement by \(f(S)\) costs
\[
  O\big(N^{-0.505\cdot 0.999}\big)
       +C\Big\langle\mathbb E_q {\bf1}_{H_Y}
                             (|Y-Y^\flat|/h)^{0.503}\Big\rangle
                           =o(N^{-0.503}).
\]
Here the range inside the temporary strip is bounded in the imaginary direction, and only that displacement is used. For the two endpoint argument functions in NHP38-4 instead use \(\Im\log(1\pm s(Y/h))\), defined through the same log-cosh formulas there. They are bounded through the enlarged strip, have bounded vertical derivatives, and take the correct angular values exactly at the respective ideal bank points. Their means are zero. Thus the same estimate holds, including the two independent jumps. Optional sampling now gives
\(\mathbb E_q{\bf1}_{H_Y}(f(S)-\int f\,dm)=o(N^{-0.503})\), which proves (1).

## 3. A signed low mass determined by the capacities of the two true walls

Let \(C_1,C_2\) be the enclosed planar compacta of the two signed real meridians, strictly nested and surrounding zero, with capacities \(c_1,c_2\). In particular \(c_2>c_1\) by strict inclusion and the normalized exterior Schwarz lemma. Start the actual conjugate pairs using the signed measure
\(\sigma=\omega_{\infty,C_2}-\omega_{\infty,C_1}\) in the first coordinate. This measure and its conjugate annihilate every bounded harmonic function exterior to \(C_1\) including infinity. The starts are on the actual marked meridians, omitting null singular points. In particular the measure has total mass zero. For either projected start,
\[
                       \int g(Y_0)\,d\sigma=\log(c_2/c_1).           \tag{3}
\]
Indeed \(g(Y)-\log|Y|+\log d\) is bounded harmonic outside \(C_1\) and zero at infinity. The equilibrium logarithmic integral of \(\log|Y|\) is \(\log c_i\) since zero belongs to the interior of \(C_i\). Symmetry gives the assertion under conjugation.

For each level let \(b(\zeta)\) be any function bounded by one on angular prime ends, equal to \(f(S)\) where the terminal base point \(x=\Phi(\zeta)\) has exactly one distinct marked label of modulus \(>1\). Read the winning sign from the short test there with a fixed tie convention, and the horizontal component from that high label. Choose the extension arbitrarily elsewhere. Put \(b_0=\int b\,dm\). Use the two angular completions \(\zeta_X,\zeta_Y\) of N241, preserving the contacting coordinate. Then
\[
 \boxed{\displaystyle
 \mathbb E_{\sigma,q}\,{\bf1}_L b(\zeta_X)
      =-\frac{\log(c_2/c_1)}{\Lambda_q}
                   \left(\int f\,dm+b_0\right)+o(N^{-0.503}) .}      \tag{4}
\]
The analogous formula holds for \(\zeta_Y\).

To prove (4), the unrestricted angular expectation is zero by harmonic sweep. On \(H_Y\) the label at \(X\) can be read by \(b\) with error \(o(N^{-0.503})\) in averaged mass. In fact the part with \(|Y|<c N\) has this cost by NHP38-1 (2). On the rest N241 (4) with the selected angular \(8/5\) bound as in N245 §4 excludes another marked high except on mass \(o(N^{-8/5})+O(N^{-8})\): its modulus would be bounded by a constant via the product estimate, forcing \(R_q\ge c'N\) in the reciprocal lower bound. The contact law has bounded angular density. This is the same multiplicity check as N247 §2. It includes all competing marks. On \(H_X\), on the retained large values, the completed conditional mean from \(z(X)\) differs from \(b_0\) by \(O(d/N)\). The small exceptional values cost \(o(N^{-0.503})\) as before. Apply (1) to \(Y\) with \(f\) and to \(X\) with the constant \(b_0\), integrate over the two probability laws and subtract, using (3). This proves (4), uniformly over the allowed extensions.

For example, set \(f=1\) and let \(b\) be the indicator of the unique high angular set. Then (4) forces a difference of order at least \(1/\log N\) in low completed mass on this set for the two genuine equilibrium starts. Restricting to either winning sign by its own indicator gives at least half this leading lower constant. These lower bounds hold on a relative-measure-one subset of each selected block by the averaged errors. The direction of the difference is determined by the capacity order. Neither formula says that the high mark at a completed angle is the actual continuation of the low partner. In particular no crossing of distinct analytic germs is inferred. The result does not by itself rule out two meridians.
