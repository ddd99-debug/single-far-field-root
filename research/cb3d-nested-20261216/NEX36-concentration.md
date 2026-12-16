# NEX36-5. The angular concentration law and a calibration on full mixed walls

Here \(dS\) is ordinary area on \(S^2\), \(p=e^{ikd\cdot x}\),
\(Hf=\int e^{ik\omega\cdot x}f(\omega)\,dS(\omega)\),
\(W=1-\omega\cdot d\), and \(J(f)=\int W|f|^2\,dS\).
For a pair of walls let \(T\delta_\omega\) be the restriction to the whole outer wall of the outgoing Dirichlet total field for the inner body and incidence \(e^{ik\omega\cdot x}\). Extend by superposition. All costs are measured on actual illumination densities, not formal shell sources.

## A. Unconditional rigidity at a nonmatching pure experiment

Consider any sequence of smooth pairs with strictly positive clearance in a smooth compact family, for which
\[
        \inf\|T\delta_d\|_{H^{1/2}(\partial B)}>0.
\]
One may use a fixed pair. Let \(h\in L^2(S^2)\) vary with the pair and let
\(T(\delta_d+h)=0,\ J(h)\to0\). Then
\[
 L=\|h\|_2\to\infty,\qquad
 \liminf 4\pi\log L\cdot J(h)\ \ge 1.                         \tag{1}
\]
In fact \(p+Hh\) tends to zero in every fixed local smooth norm. If the product tends to one, define
\[
 m=L^{-2}(\log L)^{-2},\qquad M=2\pi\log(2/m),\qquad
 K_L=\frac{\mathbf1_{W\ge m}}{M W}.
\]
Then
\[
 \|h+K_L\|_1=o(1),\qquad J(h+K_L)=o(1/\log L).                \tag{2}
\]
Consequently \(h\,dS\rightharpoonup-\delta_d\), \(\|h\|_1\to1\) and
the total angular measure \(\delta_d+h\,dS\) converges weakly to zero while its total variation tends to two. Under both probability measures \(|h|dS/\|h\|_1\) and \(W|h|^2dS/J(h)\), the law of \(-\log W/(2\log L)\) tends to the uniform law on \([0,1]\).

To prove this, smooth dependence of the incident boundary values on direction and bounded exterior solution operators give
\(\|T\delta_\omega-T\delta_d\|\le C\sqrt W\) uniformly on the family. The uniform bound follows also by using a combined field formulation on smooth local pullbacks, stability of the inverse at each member and a finite cover of the family. The positive clearance gives smooth restriction. Subtracting the forward direction before integrating gives
\[
 \left|1+\int h\,dS\right|\le C\sqrt{J(h)}.                  \tag{3}
\]
The same directional Lipschitz estimate applies to every fixed spatial derivative on compact sets, proving collapse of the total incident wave. If \(L\) stayed bounded, splitting the integral of \(h\) at \(W=\epsilon\) would give \(|\int h|\le L\sqrt{2\pi\epsilon}+\sqrt{2\pi J(h)\log(2/\epsilon)}\), contrary to (3). On \(W<m\) the integral of \(|h|\) is at most \(L\sqrt{2\pi m}=o(1)\). On \(W\ge m\) the integral of \(1/W\) is \(M\sim4\pi\log L\). Applying Cauchy–Schwarz off the cap to (3) proves (1). At equality,
\[
 J(h+K_L)=J(h)+1/M+(2/M)\Re\int_{W\ge m} h\,dS
          =o(1/\log L).
\]
The same cap split gives (2). The normalized energy measures differ in total variation by \(o(1)\) from \(W K_L^2dS/J(K_L)=K_L\,dS\), by weighted Cauchy–Schwarz. The normalized absolute densities do as well by (2). This last explicit measure is uniform in \(\log W\) between \(\log m\) and \(\log 2\), proving the law.

These estimates continue to hold if the whole trace residual tends to zero, by adding its norm to the right of (3). There is no conclusion of a positive lower bound for \(\|T\delta_d\|\) over all admissible pairs.

## B. Sharp mixed full-wall test, conditional on the stated local section

We spell out the precise local antecedent used here, so that the construction does not claim an independent validation of the older analytic iteration. In data/cb3d/nested-20261215.refs/C095-blob.txt (Git blob aad2488611d5e0b451474284eecbd49bc3db2687), see K, lines 1483, 1549–1587 and Module II, lines 1594–1656. The latter explicitly describes itself as pending independent reconstruction. The same local mechanism occurs in the R893 and R998 tests.

Use \(k=1,d=e_z\) temporarily. The antecedent is a continuous local section in the regular-wave norm \(X_\ell\) specified below on a uniform neighborhood of a compact cylinder of incidents \(q_0(\lambda)\), \(\lambda=(u,\chi)\in[2/25,9/100]\times S^1\). These are linear combinations of the regular modes of degrees 0 and 3. The section provides two analytic small deformations of the base spheres \(a,b=a+2\pi\) with strictly positive separation. It returns two real coefficients continuously and an actual outgoing field outside the inner sphere deformation. When the two coefficients vanish, adding the given incidence to that outgoing field gives zero on both complete walls. The section stays uniformly close to the spheres as the input approaches the base, with continuous control in a fixed smaller analytic norm. For small fixed \(t>0\) the input
\[
                       (1-t)q_0(\lambda)+t p                      \tag{4}
\]
has nonzero endpoint coefficient loops of respective windings \(+1,-1\). No continuation of this family to \(t=1\) is used.

Under this antecedent there are **exact mixed** matches with smooth zonal corrections supported in the open forward hemisphere, vanishing in a neighborhood of \(d\) depending on the match, attaining (1) asymptotically. In these matches the pure experiments remain uniformly nonmatching. Indeed at the base spheres the degree-one coefficient of \(p\) is nonzero. The degree-one radial determinant has absolute value
\[
    |j_1(b)y_1(a)-j_1(a)y_1(b)|=(b-a)/(a^2b^2)>0,
\]
by the elementary sine and cosine formulas with \(b-a=2\pi\). Thus the pure trace is nonzero and remains uniformly so sufficiently near the base. Fix \(t\) small and a uniform perturbation tolerance for (4) within this neighborhood and with both winding numbers preserved. This tolerance exists by continuity and compactness. For every continuous perturbed family within it, a zero of the two real coefficients exists on the cylinder. Otherwise their normalizations would give a homotopy between the two endpoint loops.

We give the input approximation in the actual norm. Write regular waves as series in \((2j+1)!!\,j_j(r)P_j(z/r)\) with coefficient norm \(\sum |a_j|\ell^j\) for the fixed large \(\ell\) of the section. The latitude wave \(V_\mu=e^{i\mu z}J_0(\rho\sqrt{1-\mu^2})\), the azimuthal average of a plane wave, has coefficients \((2j+1)i^jP_j(\mu)/(2j+1)!!\) by the zonal plane-wave expansion. Since \(|P_j|\) grows at most exponentially on complex compact sets by the Legendre recurrence, this is an entire \(X_\ell\)-valued function of \(\mu\). Choose any belt \(0<\alpha<\mu<\beta<1\). The closure of the image under \(H\) of smooth complex zonal densities compactly supported in that belt contains the two regular modes. Otherwise a continuous complex linear functional separating a missing mode from this complex subspace would vanish on \(V_\mu\) throughout the belt by testing smooth densities, hence identically. Integrating against the corresponding Legendre polynomial on \([-1,1]\) contradicts separation. This applies to the complex normed space underlying the real input space of the section. Approximate each of the two modes and combine with the original continuous coefficients to obtain smooth densities \(g_\lambda\) with uniformly bounded \(L^2\) norm and with \(H g_\lambda\) uniformly close enough to \(q_0(\lambda)\) to use less than half the tolerance.

Fix \(0<\gamma<1-\beta\). Choose smooth \(0\le\chi_N\le1\), supported in \(N^{-2}<W<\gamma\), equal to one on \(2N^{-2}\le W\le\gamma/2\). Define
\[
 Z_N=\int\frac{\chi_N(W)}{W}\,dS,\qquad
 f_N=\frac{\chi_N(W)}{Z_NW},\qquad
 \tau_N=(\log N)^{-3/4}.
\]
Direct integration with \(dS=2\pi\,dW\) on zonal functions gives
\[
 Z_N=4\pi\log N+O(1),\quad
 \int f_N=1,\quad \|f_N\|_2\asymp N/\log N,\quad
 J(f_N)\sim(4\pi\log N)^{-1}.
\]
The derivative of \(V_\mu\) is bounded on \([-1,1]\), so
\(\|p-H f_N\|_{X_\ell}\le C\int W f_N\,dS=O(1/\log N)\).
Use the exact corrections
\[
 h_{N,\lambda}=-f_N+\tau_N\{(1-t)g_\lambda+t f_N\}.
\]
The normalized total input is
\[
 \tau_N^{-1}(p+H h_{N,\lambda})
      =(1-t)H g_\lambda+t p+(\tau_N^{-1}-t)(p-H f_N).           \tag{5}
\]
The last term is \(O((\log N)^{-1/4})\) in the actual input norm. For all large \(N\) the whole cylinder (5) thus lies within the winding tolerance. Choose a zero \(\lambda_N\) for each \(N\). Its two genuine physical zero walls for (5) remain the zero walls for the original mixed input after rescaling the field by \(\tau_N\), including its outgoing part. They are small analytic deformations of nested spherical boundaries and bound connected smooth open materials with connected exteriors. The family has compact closure in smooth topology by continuity, compactness of the parameter cylinder and uniform convergence of (5) to a fixed continuous family there.

The supports of \(g_\lambda,f_N\) are disjoint. Therefore with \(h_N=h_{N,\lambda_N}\) we have \(L_N=\|h_N\|_2\asymp N/\log N\) and
\[
 J(h_N)=(1-\tau_N t)^2 J(f_N)
                   +(1-t)^2\tau_N^2 J(g_{\lambda_N})
       \sim (4\pi\log L_N)^{-1}.
\]
The point atom has coefficient exactly one, although the total incident field collapses as in A. The transformation \(y=k O^Tx\), \(O e_z=d\), restores the originally specified \(k,d\) and all full three-dimensional traces and radiation conditions for this **mixed** test. There is no removal of the diffuse term. In particular neither a vanishing weighted cost nor exact absence of diffuse support near the atom at each finite step can be substituted for the pure incidence.

## C. Why the remote return in that blob is unavailable

Lines 2012–2026 of the same blob propose a different endpoint \(D_a\cup C,D_b\cup C\), with a nonempty finite union of common far disjoint tori \(C\). Even assuming every analytic step of that construction, both materials and both entire boundaries are disconnected. Also \(\partial C\) belongs to the closure of the inner material but lies outside the outer open material. This violates strict nesting as well. The construction in B uses no such return. Its extra illumination is precisely its remaining failure of the required experiment.
