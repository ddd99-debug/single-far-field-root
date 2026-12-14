# One-sided decay at two heights of a radiating edge

## Statement

This is a test of an unbounded edge model for closing two nearly parallel zero walls in three-dimensional sound-soft scattering. The traces need not vanish on any plane patch. It is not a theorem that arbitrary finite candidates have this limiting geometry or convergence.

Use coordinates \(x,y,z\), with \(z\) the height and \(y\) along a proposed edge. Fix \(k,h,\alpha>0\). Let \(f_0(x,y),f_h(x,y)\) be continuous functions satisfying, with some finite \(C,N\),
\[
 |f_0|+|f_h|\le C(1+|x|+|y|)^N\min(1,e^{\alpha x}).
\]
Use the real horizontal Fourier transform with sign minus and variables \(\xi,\eta\). Suppose **only in the two regions** \(|\xi|>k\) that
\[
 \widehat f_h(\xi,\eta)
    =\exp(-h\sqrt{\xi^2+\eta^2-k^2})\,\widehat f_0(\xi,\eta)       \tag{1}
\]
as distributions, with the positive square root. This is the decaying evanescent law, unaffected by an incident plane of any real unit direction. Then
\[
      \widehat f_0=\widehat f_h=0
                      \quad\text{for all }\ |\eta|<\sqrt{k^2+\alpha^2}. \tag{2}
\]
The open band is sharp under the stated hypotheses. In particular the mean along the edge need not be assumed to exist, and translation invariance along the edge is unnecessary.

For a proposed total field with these two traces it is impossible that, for any real unit \(d\), there are \(L_j\to+\infty\) such that
\[
  e^{-ikd_xL_j} f_0(L_j+x,y)\longrightarrow e^{ik(d_xx+d_yy)}
               \quad\text{in }\mathcal S'(\mathbb R^2).                \tag{3}
\]
For example, the decay at the left follows if the field has zero trace on two graphs tending to heights \(0,h\) exponentially as \(x\to-\infty\), and has at most polynomially growing vertical derivatives between each graph and its limiting height, with the bounds uniform up to polynomial factors in \(y\). Here the graph deviations can be bounded by \(C(1+|x|+|y|)^N e^{\alpha x}\) on the left and the traces must also satisfy the global polynomial bound. The derivatives refer to an actual continuation on the intervening segments. The free side condition (3) is a distinct assumption.

## Proof

For \(j=0,h\), take the Fourier transform in \(y\) distributionally and the integral against \(e^{-i\zeta x}\) in \(x\), for \(-\alpha<\Im\zeta<0\). This gives a holomorphic distribution \(T_j(\zeta,\eta)\) in the sense that pairing with every smooth compact test in \(\eta\) is holomorphic in \(\zeta\). Indeed the negative \(x\) end is exponentially controlled and the positive end has the factor \(e^{x\Im\zeta}\). Differentiation in \(\zeta\) costs only polynomial factors in \(x\). On compact real intervals the growth at the upper edge is bounded by a fixed power of \(1/|\Im\zeta|\) against fixed test seminorms. The distributional boundary values are \(\widehat f_j\), by the rapid decrease of transformed test functions. The same estimates allow pairing with smooth tests in \(\eta\) depending holomorphically on \(\zeta\), including multiplication by holomorphic functions smooth up to a real interval. For the boundary assertion one can test jointly in the real frequency and \(\eta\), using convergence of the multiplied tests in all compact smooth seminorms and uniform tempered bounds of the transforms of \(e^{x\Im\zeta}f_j\) as \(\Im\zeta\uparrow0\).

Fix a compact interval \(I\) inside the band (2), and choose a depth
\[
       \max_{\eta\in I}\sqrt{(\eta^2-k^2)_+}<b<\alpha .
\]
Use an open connected simply connected corridor in the lower strip along a horizontal segment at depth \(b\) joining two vertical segments near \(\Re\zeta=\pm M\), with \(M>k+1\), reaching open intervals about \(\pm M\) on the real boundary. It can be taken thin enough that \(\zeta^2+\eta^2-k^2\) has no zeros in its closure for any \(\eta\in I\). The only possible lower zeros lie on the imaginary axis at strictly smaller depths, and the real ones lie in \([-k,k]\).

Continue \(s(\zeta,\eta)=\sqrt{\zeta^2+\eta^2-k^2}\) from the positive real choice near \(M\) along this corridor. The continuation is smooth in real \(\eta\). It gives the **negative** square root near \(-M\). Indeed for real \(\eta\) the parameter \(\eta^2-k^2\) may be deformed to zero without any root meeting the corridor, after narrowing it if necessary. The endpoint sign is constant under that deformation and at parameter zero the branch is \(\zeta\).

We recall an elementary boundary uniqueness argument. A scalar function holomorphic just below a real interval, locally of polynomial growth in inverse depth, with zero distributional boundary value there, vanishes. In a smaller rectangle take a holomorphic primitive repeatedly. Each integration along a vertical segment reduces a power divergence by one, with the last logarithmic divergence becoming integrable. The constants on a fixed lower segment are bounded after shrinking horizontally. After enough integrations the primitive is continuous up to the real interval by uniform convergence along verticals. Its boundary there has distributional derivative of the same total order equal to zero. It therefore equals a polynomial of lower degree there. Subtract this polynomial, reflect across the zero interval and apply uniqueness, then differentiate back.

Pair \(T_h-e^{-hs}T_0\) with an arbitrary compact smooth test in the interior of \(I\). At the positive real interval its boundary value vanishes by (1). The preceding uniqueness and the identity theorem make it vanish throughout the corridor. On taking boundary values at the negative interval, one obtains (1) with the opposite sign of the square root as well. The two exponential multipliers differ by a nowhere zero smooth function there. Hence both transforms vanish on the negative interval times the interior of \(I\). Apply the same boundary uniqueness to the separate \(T_j\) against each test, now continuing throughout the full strip. Their boundary values vanish at all \(\xi\) for \(\eta\) in the interior of \(I\). This proves (2) by exhaustion.

The gap persists under translation in \(x\), multiplication by a scalar, and distributional limits on the Schwartz space. The proposed limit in (3) has Fourier support at \((kd_x,kd_y)\) inside the gap and is nonzero. This proves impossibility. The graph implication follows by integrating the derivative on each vertical segment.

For sharpness let \(|\eta_0|>\sqrt{k^2+\alpha^2}\), put \(m^2=\eta_0^2-k^2\), and take \(f_0=e^{i\eta_0 y}\chi(x)\) with nonzero smooth compactly supported \(\chi\). Take \(f_h=e^{i\eta_0y}\) times the inverse Fourier transform in \(x\) of \(e^{-h\sqrt{\xi^2+m^2}}\widehat\chi(\xi)\). This is a decaying Helmholtz continuation in height with (1). The root is holomorphic and positive on the real line in the strip \(|\Im\zeta|<m\), meaning the holomorphic branch is selected by its positive real values there. Shifting the inverse Fourier integral to depth \(\alpha<m\) gives the required left bound by rapid horizontal decay of the compact smooth transform on that line. The real integral gives the global bound. Thus no larger uniform open band follows from the hypotheses.

The two evanescent laws in (1) can also be checked directly in a horizontal half-space when the field has no growing exponential on the indicated Fourier regions. The transformed Helmholtz equation there is the scalar second-order equation with roots \(\pm\sqrt{\xi^2+\eta^2-k^2}\), and the plane contributes solely inside the propagating disk. No condition on the glancing circle or any other incoming angular data was used in the proof.
